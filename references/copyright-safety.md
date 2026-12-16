# Copyright safety: footage, images, music

Not legal advice. Licences change: read each source's current licence page and save a screenshot or copy with the date.

## Footage and images
| Source | Typical licence | Notes |
|---|---|---|
| Pixabay | Pixabay Content License (commercial OK, no credit required) | Contains many AI/CGI clips. Use the API: `GET https://pixabay.com/api/videos/?key=$PIXABAY_API_KEY&id=<id>` and keep only `type == "film"` and `isAiGenerated == false`; still eyeball each clip. Send a User-Agent header |
| Pexels, Mixkit, Coverr | Free licences, commercial OK | Check each licence; no credit usually required |
| NASA, NOAA, USGS | Mostly public domain (US government) | Items credited to third parties are NOT public domain. Don't imply endorsement; no agency logos as branding |
| ESA/Webb, ESA/Hubble | CC BY 4.0 | Credit on screen |
| National space/science agencies | Varies (some allow free reproduction with credit) | Read the agency's copyright policy; credit "Courtesy: <agency>"; crop logo bugs |
| Wikimedia Commons | Per file: PD, CC0, CC BY, CC BY-SA | Open the file page; verify the image shows what it claims; skip NC/ND |
| Poly Haven | CC0 | HDRIs, textures, models for your own 3D |
| OpenStreetMap (e.g. via BlenderGIS) | ODbL | Credit "© OpenStreetMap contributors" |
| Your own 3D, graphics, screen recordings | Yours | Best for anything stock can't show honestly |
Avoid: anything ripped from YouTube/TV/films, game or film publisher media (trailers, screenshots, logos, maps), NC/ND licences,
paid stock (Getty), AI-generated clips, broadcaster footage.

## Music
- Free libraries with a clear YouTube licence and a credit line (for example NoCopyrightSounds: paste their exact "copy credit" text in the description).
- Free stock music sites are useful but **a page saying "no Content ID" proves nothing**: tracks get registered with Content ID by distributors
  (some artists' whole catalogues), sometimes after you download them.
- Avoid AI-generated music and tracks with vocals under narration.

### Claim-testing routine (do it for every track, every time)
1. Build the music into the cut (or a short test video).
2. Upload as PRIVATE. Read YouTube's copyright Checks.
3. Re-open the claims page again after 30+ minutes; delayed claims have arrived hours after a clean check.
4. Schedule only when clean. Check again after the video goes public.
5. Keep a register: track, artist, source page, licence proof, result (clean/claimed + claimant). Ban whole artists that got claimed.

## Copyright check file (per video)
A table of every clip/image (id, content, author, source page, licence, check date), every track and SFX (source, licence, risk),
and the list of banned artists confirmed absent. See `templates/copyright-check.md`.

## Platform disclosures
If narration uses an AI voice, set YouTube's "Altered or synthetic content" to YES.
