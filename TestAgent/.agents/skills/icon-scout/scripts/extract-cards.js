(() => {
  // Generic IconScout asset-card extractor.
  // Works for /illustrations, /icons, /3d-icons, /lottie-animations, /all-assets, /avatars
  // and their /free-* variants. Cards are discovered by their detail-page anchor,
  // which is stable: /<type>/<slug>_<numeric-id>  (or /free-<type>/...).
  const ITEM = /^\/(free-)?(illustration|illustrations|icon|icons|3d-icon|3d-icons|3d-illustration|3d-illustrations|lottie-animation|lottie-animations|avatar|avatars)\/[a-z0-9-]+_\d+$/i;
  const seen = new Set();
  const cards = [];

  const titleFromSlug = (href) => {
    const m = href.match(/\/([a-z0-9-]+)_\d+$/i);
    return m ? m[1].replace(/-/g, ' ').replace(/\b\w/g, c => c.toUpperCase()) : '';
  };

  for (const a of document.querySelectorAll('a[href]')) {
    const href = a.getAttribute('href');
    if (!href || !ITEM.test(href)) continue;
    const id = (href.match(/_(\d+)$/) || [])[1];
    if (!id || seen.has(id)) continue;

    const img = a.querySelector('img');
    let src = img ? (img.getAttribute('src') || img.getAttribute('data-src') || '') : '';
    if (!src) {
      const source = a.querySelector('source[srcset]');
      if (source) src = source.getAttribute('srcset').split(/[ ,]/)[0];
    }
    // Lottie cards render an <video> (mp4 preview) instead of an <img>.
    const video = a.querySelector('video');
    const videoSrc = video ? (video.getAttribute('src') || (video.querySelector('source') || {}).src || '') : '';
    seen.add(id);

    let webp = '';
    if (src) {
      webp = /[?&]f=webp/.test(src) ? src : src + (src.includes('?') ? '&' : '?') + 'f=webp';
    }

    const alt = img ? (img.getAttribute('alt') || '').replace(/\s+/g, ' ').trim() : '';
    cards.push({
      id,
      title: alt || titleFromSlug(href),
      src,            // static preview image (webp-able). empty for Lottie.
      video: videoSrc, // mp4 preview for Lottie animations
      href,
      kind: href.includes('/free-') ? 'free' : 'premium',
      webp
    });
  }

  return JSON.stringify({
    url: location.href,
    title: document.title,
    count: cards.length,
    cards
  });
})()
