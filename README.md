# Yousuf Al Qattan Technical Services (YQTS) website

Static website for **Yousuf Al Qattan Technical Services**, Dubai.
Plain HTML, CSS and JavaScript. No build step.

## Run locally

```bash
python -m http.server 5530
```

Then open http://localhost:5530

## Adding your photos and videos

Every photo and video spot currently shows a blue placeholder with its file name.
Save your file with **exactly that name** in the folder shown and it appears automatically.

| Where on the page | File(s) to add |
| --- | --- |
| Hero (top) video | `videos/hero.mp4` |
| About section | `images/about/about-1.jpg`, `images/about/about-2.jpg` |
| Services grid | `images/services/` : `electrical-works.jpg`, `plumbing-works.jpg`, `painting-works.jpg`, `gypsum-works.jpg`, `demolition.jpg`, `fit-out-works.jpg`, `tile-works.jpg`, `plaster-works.jpg`, `block-works.jpg`, `aluminium-works.jpg`, `interior-design.jpg`, `ac-cleaning-maintenance.jpg` |
| Solutions slider | `images/solutions/home-villa-renovation.jpg`, `kitchen-bathroom.jpg`, `exterior-facade.jpg`, `demolition-strip-out.jpg`, `planned-maintenance.jpg`, `emergency-call-outs.jpg` |
| Videos section | `videos/video-1.mp4` … `videos/video-4.mp4` |
| Gallery | `images/gallery/project-01.jpg` … `project-08.jpg` |
| FAQ section | `images/faqs.jpg` |

Tip: keep photos around 1600px wide and under ~400 KB, and videos short (10–20 s) and under ~8 MB.

## Contact details used

- Phone / WhatsApp: +971 55 447 0906
- Email: yousafalqattantechnicalservices@hotmail.com
- Location: Dubai, United Arab Emirates · Open 24 hours

Change them in `index.html` (search for the number) and the WhatsApp number in `js/main.js` (`var WA`).

## Deploy on Vercel

Import the folder/repository in Vercel, framework preset **Other**, no build command.
`vercel.json` already sets clean URLs, caching and security headers.
