"""Generate the repository's static typographic social preview (requires Pillow)."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

def main():
    im = Image.new('RGB', (1280, 640), '#101b2b')
    d = ImageDraw.Draw(im)
    def font(size, bold=False):
        return ImageFont.truetype('DejaVuSans-Bold.ttf' if bold else 'DejaVuSans.ttf', size)
    def text(x,y,s,size,color='#e7edf5',bold=False):
        d.text((x,y),s,font=font(size,bold),fill=color)
    d.rectangle((0,0,1280,9),fill='#35c5c7')
    text(64,53,'EMBEDDED SYSTEMS  /  TELEMETRY',22,'#65d8d8',True)
    text(60,105,'ESP32 CAN',78,bold=True)
    text(60,194,'Telemetry Node',68,bold=True)
    text(64,294,'ESP-IDF  /  FreeRTOS  /  Python',28,'#a9bed1')
    for x, title, sub in [(64,'ESP32','Firmware'),(462,'CAN','Protocol'),(860,'Python','Host pipeline')]:
        d.rounded_rectangle((x,390,x+350,510),radius=14,fill='#1c3046',outline='#41637b',width=2)
        text(x+22,407,title,34,bold=True)
        text(x+22,458,sub,23,'#a9bed1')
    for x in (414,812):
        d.line((x,450,x+48,450),fill='#35c5c7',width=3)
    text(64,565,'V2  |  Host-tested prototype',24,'#65d8d8',True)
    im.save(Path(__file__).with_name('social-preview.png'))
if __name__ == '__main__':
    main()
