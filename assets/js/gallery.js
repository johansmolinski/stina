// Bildvisare för kullsidornas galleri. Utan JavaScript öppnas bilden som vanlig länk.
(() => {
    const bilder = [...document.querySelectorAll('.galleri figure')];
    if (!bilder.length || !window.HTMLDialogElement) return;

    const visare = document.createElement('dialog');
    visare.className = 'visare';
    visare.setAttribute('aria-label', 'Bildvisare');
    visare.innerHTML = `
        <img alt="">
        <p aria-live="polite"></p>
        <button type="button" class="forra" aria-label="Föregående bild">&#8249;</button>
        <button type="button" class="nasta" aria-label="Nästa bild">&#8250;</button>
        <button type="button" class="stang" aria-label="Stäng">&#10005;</button>`;
    document.body.append(visare);

    const img = visare.querySelector('img');
    const text = visare.querySelector('p');
    let nu = 0;

    function visa(i) {
        nu = (i + bilder.length) % bilder.length;
        const figur = bilder[nu];
        img.src = figur.querySelector('a').href;
        img.alt = figur.querySelector('img').alt;
        const bildtext = figur.querySelector('figcaption');
        text.replaceChildren(...(bildtext ? bildtext.cloneNode(true).childNodes : []));
    }

    bilder.forEach((figur, i) => figur.querySelector('a').addEventListener('click', (e) => {
        if (e.ctrlKey || e.metaKey || e.shiftKey) return;
        e.preventDefault();
        visa(i);
        visare.showModal();
    }));

    visare.querySelector('.forra').addEventListener('click', () => visa(nu - 1));
    visare.querySelector('.nasta').addEventListener('click', () => visa(nu + 1));
    visare.querySelector('.stang').addEventListener('click', () => visare.close());
    visare.addEventListener('close', () => bilder[nu].querySelector('a').focus());
    visare.addEventListener('keydown', (e) => {
        if (e.key === 'ArrowLeft') visa(nu - 1);
        if (e.key === 'ArrowRight') visa(nu + 1);
    });

    let start = null;
    visare.addEventListener('touchstart', (e) => {
        start = e.touches.length === 1 ? e.touches[0] : null;
    }, { passive: true });
    visare.addEventListener('touchend', (e) => {
        if (!start) return;
        const dx = e.changedTouches[0].clientX - start.clientX;
        const dy = e.changedTouches[0].clientY - start.clientY;
        start = null;
        if (Math.abs(dx) > 40 && Math.abs(dx) > Math.abs(dy)) visa(nu + (dx < 0 ? 1 : -1));
    }, { passive: true });
})();
