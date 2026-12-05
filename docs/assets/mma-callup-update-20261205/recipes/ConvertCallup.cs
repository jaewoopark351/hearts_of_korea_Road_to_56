using System;
using System.IO;
using System.Drawing;
using System.Drawing.Drawing2D;
using System.Drawing.Imaging;
using System.Runtime.InteropServices;

public sealed class CallupConversionResult {
    public int SourceWidth;
    public int SourceHeight;
    public int Width;
    public int Height;
    public int ProtectedPixels;
    public int ReplacedPixels;
    public int ProtectedPixelChanges;
    public int AlphaChanges;
    public string ResizeMode;
    public string BorderRule;
}

public static class ConvertCallup {
    private static byte[] Pixels(Bitmap image) {
        Rectangle r = new Rectangle(0, 0, image.Width, image.Height);
        BitmapData d = image.LockBits(r, ImageLockMode.ReadOnly, PixelFormat.Format32bppArgb);
        byte[] bytes = new byte[image.Width * image.Height * 4];
        try {
            for (int y = 0; y < image.Height; y++)
                Marshal.Copy(IntPtr.Add(d.Scan0, y * d.Stride), bytes, y * image.Width * 4, image.Width * 4);
        } finally { image.UnlockBits(d); }
        return bytes;
    }

    private static Bitmap BitmapFromPixels(byte[] bytes, int width, int height) {
        Bitmap image = new Bitmap(width, height, PixelFormat.Format32bppArgb);
        Rectangle r = new Rectangle(0, 0, width, height);
        BitmapData d = image.LockBits(r, ImageLockMode.WriteOnly, PixelFormat.Format32bppArgb);
        try {
            for (int y = 0; y < height; y++)
                Marshal.Copy(bytes, y * width * 4, IntPtr.Add(d.Scan0, y * d.Stride), width * 4);
        } finally { image.UnlockBits(d); }
        return image;
    }

    public static CallupConversionResult Run(string sourcePng, string originalDds, string stagedDds, string previewPng, string maskPng) {
        byte[] before = File.ReadAllBytes(originalDds);
        int height = BitConverter.ToInt32(before, 12);
        int width = BitConverter.ToInt32(before, 16);
        if (width != 210 || height != 176 || before.Length != 128 + width * height * 4)
            throw new InvalidDataException("Unexpected DDS dimensions/payload; refuse conversion");
        byte[] oldPixels = new byte[width * height * 4];
        Array.Copy(before, 128, oldPixels, 0, oldPixels.Length);
        byte[] resizedPixels;
        int sourceWidth;
        int sourceHeight;
        using (Bitmap source = new Bitmap(sourcePng)) {
            sourceWidth = source.Width;
            sourceHeight = source.Height;
            using (Bitmap resized = new Bitmap(width, height, PixelFormat.Format32bppArgb)) {
                using (Graphics g = Graphics.FromImage(resized))
                using (ImageAttributes attributes = new ImageAttributes()) {
                    g.CompositingMode = CompositingMode.SourceCopy;
                    g.CompositingQuality = CompositingQuality.HighQuality;
                    g.InterpolationMode = InterpolationMode.HighQualityBicubic;
                    g.PixelOffsetMode = PixelOffsetMode.HighQuality;
                    attributes.SetWrapMode(WrapMode.TileFlipXY);
                    g.DrawImage(source, new Rectangle(0, 0, width, height), 0, 0, source.Width, source.Height, GraphicsUnit.Pixel, attributes);
                }
                resizedPixels = Pixels(resized);
            }
        }
        byte[] finalPixels = (byte[])oldPixels.Clone();
        byte[] maskPixels = new byte[oldPixels.Length];
        int protectedCount = 0;
        int changedProtectedCount = 0;
        int replacedCount = 0;
        int alphaChanges = 0;
        for (int y = 0; y < height; y++) {
            for (int x = 0; x < width; x++) {
                int i = (y * width + x) * 4;
                bool replace = true;
                // Preserve every non-opaque pixel and one opaque pixel around it.
                // This retains the existing photograph edge/shadow without redrawing it.
                for (int dy = -1; dy <= 1; dy++) {
                    for (int dx = -1; dx <= 1; dx++) {
                        int nx = x + dx;
                        int ny = y + dy;
                        if (nx < 0 || nx >= width || ny < 0 || ny >= height || oldPixels[(ny * width + nx) * 4 + 3] != 255)
                            replace = false;
                    }
                }
                if (replace) {
                    finalPixels[i] = resizedPixels[i];
                    finalPixels[i + 1] = resizedPixels[i + 1];
                    finalPixels[i + 2] = resizedPixels[i + 2];
                    replacedCount++;
                } else {
                    protectedCount++;
                    for (int channel = 0; channel < 4; channel++)
                        if (finalPixels[i + channel] != oldPixels[i + channel]) changedProtectedCount++;
                }
                if (finalPixels[i + 3] != oldPixels[i + 3]) alphaChanges++;
                byte maskValue = replace ? (byte)255 : (byte)0;
                maskPixels[i] = maskValue;
                maskPixels[i + 1] = maskValue;
                maskPixels[i + 2] = maskValue;
                maskPixels[i + 3] = 255;
            }
        }
        byte[] after = new byte[before.Length];
        Array.Copy(before, 0, after, 0, 128);
        Array.Copy(finalPixels, 0, after, 128, finalPixels.Length);
        File.WriteAllBytes(stagedDds, after);
        using (Bitmap output = BitmapFromPixels(finalPixels, width, height))
            output.Save(previewPng, ImageFormat.Png);
        using (Bitmap mask = BitmapFromPixels(maskPixels, width, height))
            mask.Save(maskPng, ImageFormat.Png);
        return new CallupConversionResult {
            SourceWidth = sourceWidth, SourceHeight = sourceHeight, Width = width, Height = height,
            ProtectedPixels = protectedCount, ReplacedPixels = replacedCount,
            ProtectedPixelChanges = changedProtectedCount, AlphaChanges = alphaChanges,
            ResizeMode = "System.Drawing HighQualityBicubic full-source rectangle to 210x176; no source crop, text repaint, generation, contrast, grayscale or sharpening edit",
            BorderRule = "Replace RGB only where the original pixel and all 8 neighbours have alpha 255. Preserve all RGBA elsewhere and every original alpha byte everywhere. Reuse original 128-byte DDS header unchanged."
        };
    }
}
