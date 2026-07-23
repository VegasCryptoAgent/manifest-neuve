# Manifest Neuve

Immersive WebGL bag campaign experience — local clone rebranded from Miu Miu Immersive Bags as **Manifest Neuve**.

## Live

- **Production:** https://manifest-neuve.vercel.app  
- **GitHub:** https://github.com/VegasCryptoAgent/manifest-neuve  

## Local

```bash
cd manifest-neuve
python3 server.py          # http://127.0.0.1:5200/
```

1. Open the URL and wait for the intro spinner (~1–3s).
2. Click **Enter**.
3. Explore the 3D foyer / rooms.

## Deploy

Static site on **Vercel** (CDN + `vercel.json` rewrites for client routes).

```bash
vercel --prod
```

## Stack

- Vue / Merci-Michel Vite build (static assets)
- WebGL room scenes, Basis KTX2, Draco
- Baluchon media pack under `b/`
- Soft rebrand + local preloader failsafe
