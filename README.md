# bug-bounty-toolkit

Custom recon and automation tools for bug bounty hunting.

## Tools

| Path | Description |
|------|-------------|
| `recon/wayback_urls.py` | Pull historical URLs from the Wayback CDX API |
| `http/header_diff.py` | Diff interesting response headers between two URLs |

## Usage

```bash
python3 recon/wayback_urls.py example.com -l 1000
python3 http/header_diff.py https://example.com https://staging.example.com
```

## Languages

`Python` · `Bash`
