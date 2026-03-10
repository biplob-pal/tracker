# IP Location Tracker

This is a minimal FastAPI app that returns the geolocation of visitors based on their IP request. It is suitable for deployment on GitHub/Vercel. When someone visits the deployed link, you (the owner) can see their approximate city, region, country, latitude, longitude and ISP.

The project structure:
```
requirements.txt
vercel.json
api/
    index.py
```

`vercel.json` routes all traffic to the Python handler.

---

## Local development

1. Create a virtual environment (from the workspace root):
   ```bash
   python -m venv .venv
   ```
2. Activate it:
   ```bash
   source .venv/bin/activate    # Linux/macOS
   # or .\.venv\Scripts\activate (Windows PowerShell)
   ```
3. Install dependencies:
   ```bash
   pip install --upgrade pip setuptools wheel
   pip install -r requirements.txt
   ```
4. Run the server:
   ```bash
   uvicorn api.index:app --reload --host 127.0.0.1 --port 8001
   ```
5. Test locally:
   ```bash
   curl http://127.0.0.1:8001/
   # {"ip":"127.0.0.1","city":null,...}
   ```

**Note:** the endpoint uses the `x-forwarded-for` header when available (Vercel adds that), otherwise falls back to `request.client.host`.

---

## Deploying to GitHub & Vercel

1. **Initialize a Git repository** (if not already):
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   ```
2. **Push to GitHub**:
   - Create a new repository on GitHub.
   - Add the remote and push:
     ```bash
     git remote add origin git@github.com:YOUR_USERNAME/YOUR_REPO.git
     git push -u origin main
     ```
3. **Connect to Vercel**:
   - Visit https://vercel.com and sign in with GitHub.
   - Click **Import Project** → choose the repository you pushed.
   - Ensure the root is correct and the framework is "Other" (Vercel will detect Python).
   - Vercel reads `vercel.json` to route requests to `api/index.py`.
   - Click **Deploy**.
4. After deployment, Vercel provides a URL like `https://your-app.vercel.app`.

5. Share that URL with anyone. When they visit, they will see a simple "news" style page showing their IP and location. The same endpoint can also return raw JSON if the client asks for it (useful for curl or scripts).
   Examples:
   ```bash
   curl https://your-app.vercel.app/
   # returns an HTML page

   curl -H "Accept: application/json" https://your-app.vercel.app/
   # {"ip":"203.0.113.42","city":"Dhaka",...}
   ```

6. (Optional) You can view the same data programmatically or store it in a database if you extend the app.

---

## Considerations

* The service uses [ipapi.co](https://ipapi.co/) which has a free tier and rate limits; consider switching providers or caching if you expect heavy traffic.
* IP-based geolocation is not exact.
* For privacy/legal reasons, inform visitors you are collecting location data.

---

## Extending

You can add additional endpoints, logging, or persist records to a database. The current implementation lives in `api/index.py` and simply proxies the IP to `ipapi.co`.


Enjoy! 🚀
