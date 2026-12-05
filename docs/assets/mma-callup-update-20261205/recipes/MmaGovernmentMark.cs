using System;
using System.IO;
using System.Drawing;
using System.Drawing.Imaging;
using System.Drawing.Drawing2D;
using System.Drawing.Text;

// External native composition helper. Never reads the permission-unconfirmed MMA images.
public static class MmaGovernmentMark {
 public static Rectangle ColoredMarkBounds(Bitmap b) {
  int l=b.Width,t=b.Height,r=-1,bt=-1;
  for(int y=0;y<b.Height;y++) for(int x=0;x<b.Width;x++) {
   Color c=b.GetPixel(x,y);
   if(c.A>0 && (Math.Abs(c.R-c.G)>25 || Math.Abs(c.G-c.B)>25)) {
    l=Math.Min(l,x);t=Math.Min(t,y);r=Math.Max(r,x);bt=Math.Max(bt,y);
   }
  }
  if(r<l)throw new Exception("No colored government mark found");
  return new Rectangle(l,t,r-l+1,bt-t+1);
 }
 public static Rectangle Extract(string source,string outPath) {
  using(var sourceBitmap=new Bitmap(source)) {
   Rectangle r=ColoredMarkBounds(sourceBitmap);
   using(var cropped=sourceBitmap.Clone(r,PixelFormat.Format32bppArgb))
    cropped.Save(outPath,ImageFormat.Png);
   return r;
  }
 }
 public static void Compose(string background,string mark,string fontPath,string outDds,string preview,string template,int stage) {
  using(var b=IconRenderer.Canvas(60,68)) {
   using(var g=IconRenderer.GraphicsFor(b)) {
    IconRenderer.Piece(g,background,3,4,54,56);
    // A neutral inset is part of the central emblem, leaving the branch-colored ring intact.
    using(var brush=new SolidBrush(Color.White))g.FillEllipse(brush,10,11,40,41);
    IconRenderer.Piece(g,mark,15,14,30,29);
    using(var fonts=new PrivateFontCollection()) {
     fonts.AddFontFile(fontPath);
     using(var font=new Font(fonts.Families[0],9.0f,FontStyle.Bold,GraphicsUnit.Pixel))
     using(var brush=new SolidBrush(Color.FromArgb(87,87,87)))
     using(var fmt=new StringFormat(StringFormat.GenericTypographic)) {
      fmt.Alignment=StringAlignment.Center; fmt.LineAlignment=StringAlignment.Center;
      g.TextRenderingHint=TextRenderingHint.AntiAliasGridFit;
      g.DrawString("\uBCD1\uBB34\uCCAD",font,brush,new RectangleF(13,42,34,11),fmt);
     }
    }
   }
   // Preserve the actual runtime frame and tier badge byte for byte rather than re-rendering its font.
   using(var before=IconRenderer.ReadDds(template)) {
    for(int y=0;y<68;y++)for(int x=0;x<60;x++)
     if(!(x>=6 && x<54 && y>=10 && y<52))b.SetPixel(x,y,before.GetPixel(x,y));
   }
   IconRenderer.WriteDds(b,outDds,template);
   b.Save(preview,ImageFormat.Png);
  }
 }
}
