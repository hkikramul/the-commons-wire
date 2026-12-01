(() => {
  const articleLinks = [...document.querySelectorAll('[data-bn-href][data-en-href]')];
  function syncArticleLinks() {
    const edition = document.documentElement.dataset.edition || document.documentElement.lang;
    for (const link of articleLinks) link.href = edition === 'en' ? link.dataset.enHref : link.dataset.bnHref;
  }
  syncArticleLinks();
  new MutationObserver(syncArticleLinks).observe(document.documentElement, {attributes: true, attributeFilter: ['data-edition', 'lang']});

  const search = document.querySelector('#site-search');
  const searchableItems = [...document.querySelectorAll('[data-searchable]')];
  const emptyState = document.querySelector('#search-empty');
  function updateSearch() {
    const query = search?.value.trim().toLocaleLowerCase() || '';
    let visible = 0;
    for (const item of searchableItems) {
      const haystack = `${item.dataset.search || ''} ${item.innerText}`.toLocaleLowerCase();
      item.hidden = Boolean(query && !haystack.includes(query));
      if (!item.hidden) visible++;
    }
    if (emptyState) emptyState.hidden = visible > 0 || !query;
  }
  search?.addEventListener('input', updateSearch);

  function applyEnglishPageMetadata() {
    const title = 'The Commons Wire | Grassroots media for working people';
    if (document.title !== title) document.title = title;
    const description = 'Independent, grassroots multimedia journalism centered on working people, public accountability, and evidence. Reader-supported funding is in development; no corporate, PAC, or party money.';
    document.querySelector('meta[name="description"]')?.setAttribute('content', description);
    document.querySelector('meta[property="og:title"]')?.setAttribute('content', 'The Commons Wire — News from the ground up');
    document.querySelector('meta[property="og:description"]')?.setAttribute('content', description);
    for (const link of document.querySelectorAll('a[href*="reuse-privacy.html"], a[href*="accessibility.html"]')) {
      link.href = link.href.replace(/\?lang=(bn|en)$/, '?lang=en');
    }
  }
  const originalTitle = document.title;
  const metadata = [...document.querySelectorAll('meta[name="description"], meta[property="og:title"], meta[property="og:description"]')]
    .map(element => [element, element.content]);
  function syncEdition() {
    if (document.documentElement.lang === 'en') {
      applyEnglishPageMetadata();
    } else {
      document.title = originalTitle;
      for (const [element, content] of metadata) element.content = content;
      for (const link of document.querySelectorAll('a[href*="reuse-privacy.html"], a[href*="accessibility.html"]')) {
        link.href = link.href.replace(/\?lang=en$/, '?lang=bn');
      }
    }
    updateSearch();
  }
  new MutationObserver(syncEdition).observe(document.documentElement, {
    attributes: true,
    attributeFilter: ['lang']
  });
  syncEdition();

  document.querySelector('#share-link')?.addEventListener('click', async event => {
    event.preventDefault();
    const english = document.documentElement.lang.startsWith('en');
    const message = english
      ? 'The Commons Wire — News from the ground up'
      : 'The Commons Wire — সংবাদ মাটি থেকে, শ্রমজীবী মানুষের পক্ষে';
    try {
      if (navigator.share) await navigator.share({title: document.title, text: message, url: location.href});
      else if (navigator.clipboard) {
        await navigator.clipboard.writeText(location.href);
        event.currentTarget.textContent = english ? 'Link copied' : 'লিংক কপি হয়েছে';
      } else location.hash = 'top';
    } catch {}
  });
})();
