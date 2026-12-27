# Vercel deployment and secret inventory

## What is used

| Variable | Used by | Required | Purpose |
|---|---|---:|---|
| `VITE_API_URL` | `frontend/src/App.jsx` | Yes | Public URL of the deployed FastAPI API. It is compiled into browser code, so it is not a secret. |
| `CORS_ORIGINS` | `backend/app.py` | Yes in production | Comma-separated frontend origins allowed to call the API. |
| `EARTHENGINE_PROJECT` | `backend/soil/soil_analyzer.py` | Yes | Google Cloud / Earth Engine project ID. |
| `EARTHENGINE_SERVICE_ACCOUNT` | `backend/soil/soil_analyzer.py` | Yes in production | Earth Engine service-account email. Keep server-side. |
| `EARTHENGINE_PRIVATE_KEY` | `backend/soil/soil_analyzer.py` | Yes in production | Service-account private key PEM. This is the only password-like secret currently required. Keep server-side. |

## No key is required for these services

- Open-Meteo historical weather API: public endpoint used by `backend/energy/energy_analyzer.py`.
- OpenStreetMap tiles: public tile endpoint configured in `frontend/src/App.jsx`.
- Google Earth Engine datasets are accessed with the Earth Engine project and service-account credentials above; there is no frontend API key.

## Important security rules

1. Never commit `.env`, service-account JSON files, private keys, or copied Vercel secret values.
2. Never use `VITE_` for a private value. Vite exposes every `VITE_*` value to the browser bundle.
3. Add the real values in the hosting provider's Environment Variables settings. Use separate values for Development, Preview, and Production where appropriate.
4. If a key was ever committed or pasted into a public log, revoke it in Google Cloud and create a replacement.
5. Restrict `CORS_ORIGINS` to the exact deployed frontend URL. Do not use `*` with credentials enabled.

## Recommended deployment shape

Deploy the Vite application to Vercel and deploy the FastAPI/Earth Engine service to a Python-capable backend host. The current backend performs Earth Engine sampling and several remote data requests during one request, so it needs a host with suitable Python dependencies, request duration, and memory limits. Vercel can host the frontend without exposing Earth Engine credentials.

### 1. Deploy the frontend to Vercel

- Import this repository into Vercel.
- Set the project root to `frontend`.
- Framework preset: `Vite`.
- Build command: `npm run build`.
- Output directory: `dist`.
- Add `VITE_API_URL` with the public URL of the deployed backend, for example `https://api.example.com`.
- Redeploy after changing environment variables because Vite embeds them at build time.

### 2. Configure the backend host

- Install `backend/requirements.txt`.
- Start the service with `uvicorn app:app --host 0.0.0.0 --port $PORT` from the `backend` directory.
- Add `EARTHENGINE_PROJECT`, `EARTHENGINE_SERVICE_ACCOUNT`, and `EARTHENGINE_PRIVATE_KEY` as server-side environment variables.
- Set `CORS_ORIGINS` to the exact Vercel frontend URL.
- Verify `GET /` before testing `POST /evaluate`.

### 3. Configure Google Earth Engine

- Enable Earth Engine for the Google Cloud project.
- Create a service account with the minimum access needed by the Earth Engine project.
- Register/authorize that service account for Earth Engine use.
- Generate a JSON key, copy only its `client_email` to `EARTHENGINE_SERVICE_ACCOUNT` and its `private_key` to `EARTHENGINE_PRIVATE_KEY`, then delete the downloaded key file from your machine when finished.
- Do not put these values in the frontend Vercel project.

## Local setup

Copy the templates and fill only local values:

```powershell
Copy-Item backend\.env.example backend\.env
Copy-Item frontend\.env.example frontend\.env
```

The repository ignore rules already exclude `.env` files while allowing the `.env.example` templates.

## Deployment limitation to resolve before production

This repository currently has two deployable parts, but no Vercel Python function entrypoint or `vercel.json`. The frontend can be deployed to Vercel now. The backend should not be assumed to work on Vercel merely by selecting the repository: it must first be adapted to a Vercel Python function and tested against Vercel's dependency, timeout, and package-size limits, or hosted separately as described above.
