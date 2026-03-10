from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, JSONResponse
import requests

app = FastAPI()

@app.get("/", response_class=HTMLResponse)
async def track_user(request: Request):

    # get real client IP (important for Vercel)
    ip = request.headers.get("x-forwarded-for", request.client.host)

    # get location info
    res = requests.get(f"https://ipapi.co/{ip}/json/")
    data = res.json()

    # choose response format based on Accept header
    accept = request.headers.get("accept", "")
    if "application/json" in accept:
        return JSONResponse(
            {
                "ip": ip,
                "city": data.get("city"),
                "region": data.get("region"),
                "country": data.get("country_name"),
                "latitude": data.get("latitude"),
                "longitude": data.get("longitude"),
                "isp": data.get("org"),
            }
        )

    # render simple news-style HTML page
    html = f"""<!doctype html>
<html lang=\"en\">
<head>
  <meta charset=\"utf-8\">
  <meta name=\"viewport\" content=\"width=device-width,initial-scale=1\">
  <title>Your location</title>
  <style>
    body {{ font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,Oxygen,Ubuntu,Cantarell,'Open Sans','Helvetica Neue',sans-serif; background:#fdfdfd;color:#333;line-height:1.6;padding:1rem;max-width:600px;margin:auto; }}
    header {{ text-align:center;margin-bottom:2rem; }}
    .card {{ background:#fff;border:1px solid #ddd;border-radius:8px;padding:1.5rem;box-shadow:0 2px 4px rgba(0,0,0,0.05); }}
    ul {{ list-style:none;padding:0; }}
    li {{ margin:0.5rem 0; }}
  </style>
</head>
<body>
  <header>
    <h1>Location News</h1>
    <p>Breaking: We tracked your IP address!</p>
  </header>
  <article class=\"card\">
    <h2>IP: {ip}</h2>
    <ul>
      <li><strong>City:</strong> {data.get('city') or 'Unknown'}</li>
      <li><strong>Region:</strong> {data.get('region') or 'Unknown'}</li>
      <li><strong>Country:</strong> {data.get('country_name') or 'Unknown'}</li>
      <li><strong>Latitude:</strong> {data.get('latitude') or 'N/A'}</li>
      <li><strong>Longitude:</strong> {data.get('longitude') or 'N/A'}</li>
      <li><strong>ISP:</strong> {data.get('org') or 'Unknown'}</li>
    </ul>
  </article>
  <footer style=\"text-align:center;margin-top:2rem;font-size:0.8rem;color:#666;\">
    <p>Powered by <a href=\"https://ipapi.co\" target=\"_blank\" rel=\"noopener\">ipapi.co</a></p>
  </footer>
</body>
</html>"""

    return HTMLResponse(content=html)