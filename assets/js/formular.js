// Skickar kontaktformuläret utan att lämna sidan.
document.querySelectorAll('.formular').forEach((form) => {
    const svar = form.querySelector('.svar');
    const knapp = form.querySelector('button');
    form.addEventListener('submit', async (e) => {
        e.preventDefault();
        knapp.disabled = true;
        svar.className = 'svar';
        svar.textContent = 'Skickar …';
        let fel = 'Det gick inte att skicka. Kontrollera uppkopplingen och försök igen.';
        try {
            const r = await fetch(form.action, {
                method: 'POST',
                headers: { Accept: 'application/json' },
                body: new URLSearchParams(new FormData(form)),
            });
            window.turnstile?.reset(); // koden från robotkontrollen gäller bara en gång
            if (r.ok) {
                form.reset();
                svar.classList.add('svar-ok');
                svar.textContent = 'Tack! Ditt meddelande är skickat. Vi svarar till din e-post.';
                knapp.disabled = false;
                return;
            }
            fel = (await r.json()).svar || fel;
        } catch { /* visar standardfelet */ }
        svar.classList.add('svar-fel');
        svar.textContent = fel;
        knapp.disabled = false;
    });
});
