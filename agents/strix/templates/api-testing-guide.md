# Strix API / OpenAPI / Swagger / Postman Testing Quick Reference

## 1. OpenAPI / Swagger Specification + Live Endpoint
```powershell
d:\Projects\Agents\agents\strix\.venv\Scripts\python.exe d:\Projects\Agents\agents\strix\scripts\strix_fallback.py -n `
  -t .\openapi.yaml `
  -t https://api.staging.example.com `
  --max-budget 20 `
  --instruction "Tenant A token: <tokenA>. Tenant B token: <tokenB>. Focus on BOLA/IDOR, BFLA, and mass assignment."
```

## 2. Postman Collection Export (.json)
```powershell
d:\Projects\Agents\agents\strix\.venv\Scripts\python.exe d:\Projects\Agents\agents\strix\scripts\strix_fallback.py -n `
  -t .\collection.postman_collection.json `
  -t https://api.staging.example.com `
  --max-budget 20
```

## 3. Live Postman Collection by UUID (requires `POSTMAN_API_KEY`)
```powershell
$env:POSTMAN_API_KEY = "<YOUR_POSTMAN_API_KEY>"
d:\Projects\Agents\agents\strix\.venv\Scripts\python.exe d:\Projects\Agents\agents\strix\scripts\strix_fallback.py -n `
  -t "postman://<collection-uuid>?env=<environment-uuid>" `
  -t https://api.staging.example.com `
  --max-budget 20
```

## 4. gRPC / GraphQL / Multi-Target Notes
- **gRPC**: Pass `.proto` via `--workspace-file .\service.proto` (not `-t`).
- **GraphQL**: Target the GraphQL URL and specify in `--instruction` whether introspection is enabled and to test batching/aliasing and per-field auth.
- **White-box + Black-box**: Combine `-t .\services\api -t .\openapi.yaml -t https://api.staging.example.com`.
- **Cloud alternative (no Docker required)**: `d:\Projects\Agents\agents\strix\.venv\Scripts\strix.exe cloud scans start --source . --yes --wait`
