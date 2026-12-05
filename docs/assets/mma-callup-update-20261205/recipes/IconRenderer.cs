using System;
using System.IO;
using System.Drawing;
using System.Drawing.Drawing2D;
using System.Drawing.Imaging;
using System.Runtime.InteropServices;
public static class IconRenderer {
 public static Bitmap Canvas(int w,int h) { return new Bitmap(w,h,PixelFormat.Format32bppArgb); }
 public static Graphics GraphicsFor(Bitmap b) {
  var g=Graphics.FromImage(b); g.Clear(Color.Transparent);g.CompositingMode=CompositingMode.SourceOver;
  g.InterpolationMode=InterpolationMode.HighQualityBicubic;g.PixelOffsetMode=PixelOffsetMode.HighQuality;
  g.SmoothingMode=SmoothingMode.AntiAlias;return g;
 }
 public static void Piece(Graphics g,string path,float x,float y,float w,float h) {
  using(var b=new Bitmap(path)) {
   int l=b.Width,t=b.Height,r=-1,bot=-1;
   for(int yy=0;yy<b.Height;yy++) for(int xx=0;xx<b.Width;xx++) if(b.GetPixel(xx,yy).A>4) { l=Math.Min(l,xx);r=Math.Max(r,xx);t=Math.Min(t,yy);bot=Math.Max(bot,yy); }
   if(r<l)throw new Exception("Empty PNG: "+path);
   var src=new Rectangle(l,t,r-l+1,bot-t+1);float s=Math.Min(w/src.Width,h/src.Height);
   var dst=new RectangleF(x+(w-src.Width*s)/2,y+(h-src.Height*s)/2,src.Width*s,src.Height*s);
   using(var attrs=new ImageAttributes()) {
    attrs.SetWrapMode(WrapMode.TileFlipXY);
    if(Path.GetFileName(path)=="Ship Submarine.png") {
     var cm=new ColorMatrix();cm.Matrix00=1.65f;cm.Matrix11=1.65f;cm.Matrix22=1.65f;attrs.SetColorMatrix(cm);
    }
    g.DrawImage(b,Rectangle.Round(dst),src.X,src.Y,src.Width,src.Height,GraphicsUnit.Pixel,attrs);
   }
  }
 }
 public static void Badge(Graphics g,int stage,bool idea) {
  if(stage<1)return;float y=idea?55:70,w=stage==3?25:21,x=(idea?60:100)/2f-w/2;
  using(var fill=new SolidBrush(Color.FromArgb(248,34,39,43)))g.FillRectangle(fill,x,y,w,12);
  using(var pen=new Pen(Color.FromArgb(222,186,105),1))g.DrawRectangle(pen,x,y,w,12);
  using(var f=new Font("Georgia",9,FontStyle.Bold,GraphicsUnit.Pixel))
  using(var brush=new SolidBrush(Color.FromArgb(255,232,181)))
  using(var format=new StringFormat(){Alignment=StringAlignment.Center,LineAlignment=StringAlignment.Center})
    g.DrawString(new string('I',stage),f,brush,new RectangleF(x,y-0.5f,w,12),format);
 }
 public static void Medical(Graphics g,float x,float y,float size) {
  using(var fill=new SolidBrush(Color.FromArgb(245,236,222)))g.FillEllipse(fill,x-1,y-1,size+2,size+2);
  using(var red=new SolidBrush(Color.FromArgb(174,40,38))){g.FillRectangle(red,x+size*.33f,y,size*.34f,size);g.FillRectangle(red,x,y+size*.33f,size,size*.34f);}
 }
 public static void Inspection(Graphics g,float x,float y,float size) {
  using(var shadow=new Pen(Color.FromArgb(230,30,36,35),size*.23f))g.DrawLines(shadow,new PointF[]{new PointF(x,y+size*.5f),new PointF(x+size*.35f,y+size*.84f),new PointF(x+size,y)});
  using(var p=new Pen(Color.FromArgb(232,210,139),size*.13f))g.DrawLines(p,new PointF[]{new PointF(x,y+size*.5f),new PointF(x+size*.35f,y+size*.84f),new PointF(x+size,y)});
 }
 public static void Snowflake(Graphics g,float x,float y,float size) {
  using(var bg=new SolidBrush(Color.FromArgb(235,42,68,87)))g.FillEllipse(bg,x-2,y-2,size+4,size+4);
  float cx=x+size/2,cy=y+size/2,r=size*.46f;
  using(var p=new Pen(Color.FromArgb(234,248,255),1.3f)) {
   for(int i=0;i<6;i++) {
    double a=Math.PI*i/3;float dx=(float)Math.Cos(a),dy=(float)Math.Sin(a);
    g.DrawLine(p,cx,cy,cx+r*dx,cy+r*dy);
    float bx=cx+r*.64f*dx,by=cy+r*.64f*dy;
    for(int s=-1;s<=1;s+=2){double aa=a+s*Math.PI/3;g.DrawLine(p,bx,by,bx+r*.32f*(float)Math.Cos(aa),by+r*.32f*(float)Math.Sin(aa));}
   }
  }
 }
 public static Bitmap ReadDds(string path) {
  byte[] d=File.ReadAllBytes(path);int w=BitConverter.ToInt32(d,16),h=BitConverter.ToInt32(d,12);
  if(BitConverter.ToInt32(d,84)!=0 || BitConverter.ToInt32(d,88)!=32)throw new Exception("Expected BGRA32 DDS "+path);
  var b=Canvas(w,h);var data=b.LockBits(new Rectangle(0,0,w,h),ImageLockMode.WriteOnly,PixelFormat.Format32bppArgb);
  for(int y=0;y<h;y++)Marshal.Copy(d,128+y*w*4,IntPtr.Add(data.Scan0,y*data.Stride),w*4);
  b.UnlockBits(data);return b;
 }
 public static void WriteDds(Bitmap b,string path,string template) {
  var header=new byte[128];Array.Copy(File.ReadAllBytes(template),header,128);
  if(BitConverter.ToInt32(header,16)!=b.Width || BitConverter.ToInt32(header,12)!=b.Height)throw new Exception("Native header dimension mismatch");
  var rect=new Rectangle(0,0,b.Width,b.Height);var data=b.LockBits(rect,ImageLockMode.ReadOnly,PixelFormat.Format32bppArgb);
  using(var stream=File.Create(path)){stream.Write(header,0,128);var row=new byte[b.Width*4];for(int y=0;y<b.Height;y++){Marshal.Copy(IntPtr.Add(data.Scan0,y*data.Stride),row,0,row.Length);stream.Write(row,0,row.Length);}}
  b.UnlockBits(data);
 }
}
