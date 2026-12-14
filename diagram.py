from PIL import Image, ImageDraw, ImageFont
def F(s,b=False): return ImageFont.truetype(f"/usr/share/fonts/truetype/dejavu/DejaVuSans{'-Bold' if b else ''}.ttf",s)
im=Image.new("RGB",(1200,1200),"#0f172a"); d=ImageDraw.Draw(im)
d.text((60,50),"Sales Star Schema",font=F(60,True),fill="white")
def box(x,y,title,cols,color):
    h=70+len(cols)*40
    d.rounded_rectangle((x,y,x+320,y+h),16,fill="#1e293b",outline=color,width=4)
    d.text((x+20,y+15),title,font=F(30,True),fill=color)
    for i,c in enumerate(cols): d.text((x+20,y+65+i*40),c,font=F(25),fill="#e2e8f0")
dims=[(60,190,"dim_date",["DateKey (PK)","Date","Month","Quarter"]),
      (820,190,"dim_product",["ProductKey (PK)","Product","Category","UnitPrice"]),
      (60,820,"dim_customer",["CustomerKey (PK)","Customer","Segment"]),
      (820,820,"dim_region",["RegionKey (PK)","Region"])]
ends=[((380,330),(440,480)),((820,330),(760,480)),((380,900),(440,800)),((820,900),(760,800))]
for a,b in ends:
    d.line((a,b),fill="#94a3b8",width=4)
    d.text((a[0]-8,a[1]-40),"1",font=F(30,True),fill="white")
    d.text((b[0]-8,b[1]-18),"*",font=F(40,True),fill="white")
box(440,450,"fact_sales",["SaleID","DateKey (FK)","ProductKey (FK)","CustomerKey (FK)","RegionKey (FK)","Quantity","Amount"],"#fbbf24")
for x,y,t,c in dims: box(x,y,t,c,"#38bdf8")
d.text((60,1130),"1 → * : one dimension row links to many sales",font=F(26),fill="#94a3b8")
im.save("star_schema.png")
