import re, math
def _parse_sqft(prompt: str):
    m = re.search(r'(\d{3,7})\s*(?:sq\.?ft|sqft|sq\sft|ft2|sq)', prompt, re.IGNORECASE)
    if m:
        return int(m.group(1))
    m2 = re.search(r'(\d{3,7})', prompt)
    if m2:
        return int(m2.group(1))
    return 2500

def generate_site_plan(prompt: str, address=None):
    sqft = _parse_sqft(prompt)
    aspect = 1.6
    width = int(math.sqrt(sqft * aspect))
    height = int(sqft / width) if width>0 else int(sqft/40)
    pad = 10
    x0, y0 = pad, pad
    x1, y1 = x0 + width, y0 + height
    stall_w, stall_h = 9, 18
    stalls_per_row = 10
    parking = []
    px = x0
    py = y1 + pad + 10
    count = min(60, max(10, sqft // 100))
    remaining = count
    while remaining>0:
        for i in range(stalls_per_row):
            if remaining<=0: break
            sx = px + i*(stall_w+2)
            sy = py
            parking.append([[sx,sy],[sx+stall_w,sy],[sx+stall_w,sy+stall_h],[sx,sy+stall_h],[sx,sy]])
            remaining -= 1
        py += stall_h + 6
    features = [
        { "type":"Feature", "properties":{"name":"building","area":sqft},
          "geometry":{"type":"Polygon","coordinates":[[[x0,y0],[x1,y0],[x1,y1],[x0,y1],[x0,y0]]]}} 
    ]
    for idx,p in enumerate(parking):
        features.append({"type":"Feature","properties":{"name":"stall","index":idx+1},"geometry":{"type":"Polygon","coordinates":[p]}})
    geojson = {"type":"FeatureCollection","features":features}
    max_x = x1 + 200
    max_y = py + 100
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {max_x} {max_y}" width="100%" height="100%">'
    svg += f'<rect x="{x0}" y="{y0}" width="{width}" height="{height}" stroke="#0B3B60" fill="#fff" stroke-width="2"/>'
    for p in parking:
        x = p[0][0]; y = p[0][1]; w = p[1][0]-p[0][0]; h = p[2][1]-p[1][1] if (p[2][1]-p[1][1])!=0 else 18
        svg += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" stroke="#666" fill="none" stroke-width="0.8"/>'
    svg += f'<text x="10" y="{max_y-20}" font-size="10" fill="#333">SiteFit — Generated plan • sqft={sqft} • stalls={len(parking)}</text>'
    svg += '</svg>'
    return geojson, svg
