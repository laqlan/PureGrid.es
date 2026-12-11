import { useEffect, useState } from 'react';
import { content, EMAIL, Lang, PHONE_DISPLAY, PHONE_WA, waLink } from './content';
import Legal, { LegalPage } from './Legal';

const LEGAL_PAGES: LegalPage[] = ['aviso-legal', 'privacidad', 'cookies'];
const readRoute = () => window.location.hash.replace('#', '') as LegalPage | string;

const WaIcon = ({ className = 'w-5 h-5' }: { className?: string }) => (
  <svg className={className} fill="currentColor" viewBox="0 0 24 24" aria-hidden="true">
    <path d="M17.47 14.38c-.3-.15-1.76-.87-2.03-.97-.27-.1-.47-.15-.67.15-.2.3-.77.97-.94 1.16-.17.2-.35.22-.64.08-.3-.15-1.26-.46-2.39-1.48-.88-.79-1.48-1.76-1.65-2.06-.17-.3-.02-.46.13-.6.13-.14.3-.35.45-.52.15-.17.2-.3.3-.5.1-.2.05-.37-.03-.52-.07-.15-.67-1.61-.91-2.2-.24-.58-.49-.5-.67-.51h-.57c-.2 0-.52.07-.79.37-.27.3-1.04 1.02-1.04 2.48s1.06 2.88 1.21 3.07c.15.2 2.1 3.2 5.08 4.49.71.31 1.26.49 1.69.63.71.22 1.36.19 1.87.12.57-.09 1.76-.72 2.01-1.41.25-.7.25-1.29.17-1.41-.07-.13-.27-.2-.57-.35M12.05 21.79h-.01a9.87 9.87 0 01-5.03-1.38l-.36-.21-3.74.98 1-3.65-.24-.37a9.86 9.86 0 01-1.51-5.26c0-5.45 4.44-9.88 9.89-9.88a9.83 9.83 0 019.88 9.89c0 5.45-4.44 9.88-9.88 9.88m8.41-18.3A11.82 11.82 0 0012.05 0C5.5 0 .16 5.34.16 11.89c0 2.1.55 4.14 1.59 5.95L.06 24l6.3-1.65a11.88 11.88 0 005.68 1.45h.01c6.55 0 11.89-5.34 11.89-11.89 0-3.18-1.24-6.16-3.48-8.41z" />
  </svg>
);

const Check = () => (
  <svg className="mt-0.5 h-5 w-5 flex-shrink-0 text-cyan-300" fill="none" stroke="currentColor" strokeWidth={2.5} viewBox="0 0 24 24" aria-hidden="true">
    <path strokeLinecap="round" strokeLinejoin="round" d="M5 13l4 4L19 7" />
  </svg>
);

function SectionTitle({ eyebrow, title, subtitle }: { eyebrow: string; title: string; subtitle?: string }) {
  return (
    <div className="mx-auto mb-14 max-w-3xl text-center">
      <p className="mb-3 text-sm font-semibold uppercase tracking-[0.3em] text-sky-300">{eyebrow}</p>
      <h2 className="text-3xl font-extrabold text-white md:text-5xl">{title}</h2>
      {subtitle && <p className="mt-4 text-lg text-slate-300">{subtitle}</p>}
    </div>
  );
}

function getInitialLang(): Lang {
  try {
    const saved = localStorage.getItem('pg-lang');
    if (saved === 'es' || saved === 'en') return saved;
  } catch {
    /* storage unavailable */
  }
  return navigator.language?.toLowerCase().startsWith('es') ? 'es' : navigator.language ? 'en' : 'es';
}

export default function App() {
  const [lang, setLang] = useState<Lang>(getInitialLang);
  const [scrolled, setScrolled] = useState(false);
  const [menuOpen, setMenuOpen] = useState(false);
  const [openFaq, setOpenFaq] = useState<number | null>(0);
  const t = content[lang];
  const [route, setRoute] = useState<string>(readRoute);
  const legal = LEGAL_PAGES.includes(route as LegalPage) ? (route as LegalPage) : null;

  useEffect(() => {
    const onHash = () => {
      setRoute(readRoute());
      if (LEGAL_PAGES.includes(readRoute() as LegalPage)) window.scrollTo(0, 0);
    };
    window.addEventListener('hashchange', onHash);
    return () => window.removeEventListener('hashchange', onHash);
  }, []);

  const [form, setForm] = useState({ name: '', business: '', town: '', interest: '', message: '' });

  useEffect(() => {
    document.documentElement.lang = lang;
    try {
      localStorage.setItem('pg-lang', lang);
    } catch {
      /* storage unavailable */
    }
  }, [lang]);

  useEffect(() => {
    const onScroll = () => setScrolled(window.scrollY > 20);
    window.addEventListener('scroll', onScroll);
    return () => window.removeEventListener('scroll', onScroll);
  }, []);

  const go = (id: string) => {
    setMenuOpen(false);
    if (legal) {
      history.pushState(null, '', window.location.pathname);
      setRoute('');
      setTimeout(() => document.getElementById(id)?.scrollIntoView({ behavior: 'smooth' }), 50);
      return;
    }
    document.getElementById(id)?.scrollIntoView({ behavior: 'smooth' });
  };

  const navItems: [string, string][] = [
    ['packages', t.nav.packages],
    ['work', t.nav.work],
    ['about', t.nav.about],
    ['faq', t.nav.faq],
    ['contact', t.nav.contact],
  ];

  const submit = (e: React.FormEvent) => {
    e.preventDefault();
    const c = t.contact;
    const lines = [
      c.waIntro,
      form.name && `${c.name}: ${form.name}`,
      form.business && `${c.business}: ${form.business}`,
      form.town && `${c.town}: ${form.town}`,
      form.interest && `${c.interest}: ${form.interest}`,
      form.message,
    ].filter(Boolean);
    window.open(waLink(lines.join('\n')), '_blank', 'noopener');
  };

  const LangToggle = () => (
    <div className="flex rounded-full border border-slate-700 bg-slate-900/80 p-0.5 text-xs font-semibold">
      {(['es', 'en'] as Lang[]).map((l) => (
        <button
          key={l}
          onClick={() => setLang(l)}
          aria-pressed={lang === l}
          className={`rounded-full px-3 py-1.5 transition-colors ${lang === l ? 'bg-sky-400 text-slate-950' : 'text-slate-300 hover:text-white'}`}
        >
          {l.toUpperCase()}
        </button>
      ))}
    </div>
  );

  return (
    <div className="relative min-h-screen overflow-hidden bg-slate-950 text-slate-100">
      <div className="pointer-events-none absolute inset-0 -z-0 overflow-hidden">
        <div className="absolute left-1/2 top-[-20rem] h-[520px] w-[1100px] -translate-x-1/2 rounded-full bg-sky-500/20 blur-3xl" />
        <div className="absolute right-0 top-[60rem] h-[420px] w-[700px] rounded-full bg-cyan-400/10 blur-3xl" />
      </div>

      {/* Header */}
      <header className={`fixed inset-x-0 top-0 z-50 transition-all ${scrolled ? 'border-b border-slate-800/70 bg-slate-950/95 backdrop-blur-xl' : 'bg-slate-950/70'}`}>
        <div className="mx-auto flex h-18 max-w-7xl items-center justify-between px-5 py-3 lg:px-8">
          <button onClick={() => go('home')} className="flex items-center gap-2.5" aria-label="PureGrid">
            <img src="/icon.png" alt="" className="h-9 w-auto" onError={(e) => (e.currentTarget.style.display = 'none')} />
            <span className="text-xl font-bold tracking-tight text-white">PureGrid</span>
          </button>
          <nav className="hidden items-center gap-7 md:flex">
            {navItems.map(([id, label]) => (
              <button key={id} onClick={() => go(id)} className="text-sm font-medium text-slate-200 transition-colors hover:text-sky-300">
                {label}
              </button>
            ))}
          </nav>
          <div className="flex items-center gap-3">
            <LangToggle />
            <a
              href={waLink(t.hero.waText)}
              target="_blank"
              rel="noopener noreferrer"
              className="hidden items-center gap-2 rounded-full bg-gradient-to-r from-sky-500 to-cyan-400 px-5 py-2.5 text-sm font-semibold text-slate-950 shadow-lg shadow-sky-500/30 transition-transform hover:scale-105 sm:flex"
            >
              <WaIcon /> WhatsApp
            </a>
            <button onClick={() => setMenuOpen(!menuOpen)} className="rounded-lg p-2 hover:bg-slate-900 md:hidden" aria-label="Menu">
              <svg className="h-6 w-6" fill="none" stroke="currentColor" strokeWidth={2} viewBox="0 0 24 24">
                <path strokeLinecap="round" d={menuOpen ? 'M6 18L18 6M6 6l12 12' : 'M4 6h16M4 12h16M4 18h16'} />
              </svg>
            </button>
          </div>
        </div>
        {menuOpen && (
          <nav className="flex flex-col gap-1 border-t border-slate-800 bg-slate-950 px-5 py-4 md:hidden">
            {navItems.map(([id, label]) => (
              <button key={id} onClick={() => go(id)} className="py-2 text-left font-medium text-slate-100">
                {label}
              </button>
            ))}
          </nav>
        )}
      </header>

      {legal ? (
        <main className="relative">
          <Legal page={legal} backLabel={lang === 'es' ? 'Volver al inicio' : 'Back to home'} />
        </main>
      ) : (
      <main className="relative">
        {/* Hero */}
        <section id="home" className="relative px-5 pb-20 pt-36 lg:px-8 lg:pt-44">
          <div className="mx-auto max-w-5xl text-center">
            <p className="mb-5 inline-block rounded-full border border-sky-400/30 bg-sky-400/10 px-4 py-1.5 text-sm font-semibold text-sky-200">{t.hero.eyebrow}</p>
            <h1 className="text-4xl font-extrabold leading-tight text-white md:text-6xl">
              {t.hero.title1}
              <span className="block bg-gradient-to-r from-sky-300 to-cyan-200 bg-clip-text text-transparent">{t.hero.title2}</span>
            </h1>
            <p className="mx-auto mt-6 max-w-2xl text-lg text-slate-300 md:text-xl">{t.hero.subtitle}</p>
            <div className="mt-10 flex flex-col items-center justify-center gap-4 sm:flex-row">
              <button onClick={() => go('packages')} className="w-full rounded-full bg-sky-400 px-8 py-4 font-semibold text-slate-950 shadow-xl shadow-sky-500/30 transition-transform hover:scale-105 sm:w-auto">
                {t.hero.ctaPrimary}
              </button>
              <a
                href={waLink(t.hero.waText)}
                target="_blank"
                rel="noopener noreferrer"
                className="flex w-full items-center justify-center gap-2 rounded-full border border-slate-600 px-8 py-4 font-semibold text-white transition-colors hover:border-green-400 hover:text-green-300 sm:w-auto"
              >
                <WaIcon /> {t.hero.ctaSecondary}
              </a>
            </div>
            <ul className="mt-10 flex flex-wrap justify-center gap-x-8 gap-y-3 text-sm text-slate-300">
              {t.hero.badges.map((b) => (
                <li key={b} className="flex items-center gap-2">
                  <Check /> {b}
                </li>
              ))}
            </ul>
          </div>
        </section>

        {/* Problem */}
        <section id="services" className="px-5 py-20 lg:px-8">
          <div className="mx-auto max-w-6xl">
            <SectionTitle eyebrow={t.problem.eyebrow} title={t.problem.title} />
            <div className="grid gap-6 md:grid-cols-3">
              {t.problem.items.map((it, i) => (
                <div key={i} className="rounded-3xl border border-slate-800 bg-slate-900/70 p-7">
                  <div className="mb-4 flex h-10 w-10 items-center justify-center rounded-xl bg-sky-400/15 font-bold text-sky-300">{i + 1}</div>
                  <h3 className="mb-2 text-lg font-semibold text-white">{it.title}</h3>
                  <p className="text-slate-300">{it.text}</p>
                </div>
              ))}
            </div>
          </div>
        </section>

        {/* Packages */}
        <section id="packages" className="px-5 py-20 lg:px-8">
          <div className="mx-auto max-w-6xl">
            <SectionTitle eyebrow={t.packages.eyebrow} title={t.packages.title} subtitle={t.packages.subtitle} />
            <div className="grid gap-6 lg:grid-cols-3">
              {t.packages.items.map((p) => (
                <div
                  key={p.id}
                  className={`relative flex flex-col rounded-3xl border p-8 ${p.highlight ? 'border-sky-400/60 bg-gradient-to-b from-sky-500/15 to-slate-900 shadow-2xl shadow-sky-500/20' : 'border-slate-800 bg-slate-900/70'}`}
                >
                  <h3 className="text-xl font-bold text-white">{p.name}</h3>
                  <p className="mt-1 text-slate-400">{p.tagline}</p>
                  <div className="mt-6 flex items-baseline gap-2">
                    <span className="text-4xl font-extrabold text-white">{p.price}</span>
                    <span className="text-sm text-slate-400">{p.priceNote}</span>
                  </div>
                  <ul className="mt-6 flex-1 space-y-3">
                    {p.features.map((f) => (
                      <li key={f} className="flex gap-3 text-slate-200">
                        <Check /> <span>{f}</span>
                      </li>
                    ))}
                  </ul>
                  <a
                    href={waLink(t.packages.waText(p.name))}
                    target="_blank"
                    rel="noopener noreferrer"
                    className={`mt-8 block rounded-full px-6 py-3.5 text-center font-semibold transition-transform hover:scale-105 ${p.highlight ? 'bg-sky-400 text-slate-950' : 'border border-slate-600 text-white hover:border-sky-400'}`}
                  >
                    {p.cta}
                  </a>
                </div>
              ))}
            </div>
            <p className="mt-6 text-center text-sm text-slate-400">{t.packages.vat}</p>
          </div>
        </section>

        {/* Process */}
        <section className="px-5 py-20 lg:px-8">
          <div className="mx-auto max-w-6xl">
            <SectionTitle eyebrow={t.process.eyebrow} title={t.process.title} />
            <ol className="grid gap-6 md:grid-cols-2 lg:grid-cols-4">
              {t.process.steps.map((s, i) => (
                <li key={i} className="rounded-3xl border border-slate-800 bg-slate-900/50 p-6">
                  <span className="text-sm font-bold text-sky-300">0{i + 1}</span>
                  <h3 className="mt-2 mb-2 font-semibold text-white">{s.title}</h3>
                  <p className="text-sm text-slate-300">{s.text}</p>
                </li>
              ))}
            </ol>
          </div>
        </section>

        {/* Work */}
        <section id="work" className="px-5 py-20 lg:px-8">
          <div className="mx-auto max-w-6xl">
            <SectionTitle eyebrow={t.work.eyebrow} title={t.work.title} subtitle={t.work.subtitle} />
            <div className="grid gap-6 md:grid-cols-2">
              {t.work.items.map((w) => (
                <div key={w.name} className="rounded-3xl border border-slate-800 bg-gradient-to-br from-slate-900 to-slate-950 p-7">
                  <div className="mb-3 flex items-center justify-between gap-3">
                    <h3 className="text-xl font-bold text-white">{w.name}</h3>
                    <span className="rounded-full bg-sky-400/15 px-3 py-1 text-xs font-semibold text-sky-200">{w.tag}</span>
                  </div>
                  <p className="text-sm font-medium text-slate-400">{w.type}</p>
                  <p className="mt-3 text-slate-300">{w.text}</p>
                  {w.url && (
                    <a href={w.url} target="_blank" rel="noopener noreferrer" className="mt-4 inline-block font-semibold text-sky-300 hover:text-sky-200">
                      {t.work.visit} →
                    </a>
                  )}
                </div>
              ))}
            </div>
          </div>
        </section>

        {/* About */}
        <section id="about" className="px-5 py-20 lg:px-8">
          <div className="mx-auto grid max-w-6xl items-center gap-12 lg:grid-cols-2">
            <div>
              <p className="mb-3 text-sm font-semibold uppercase tracking-[0.3em] text-sky-300">{t.about.eyebrow}</p>
              <h2 className="mb-6 text-3xl font-extrabold text-white md:text-5xl">{t.about.title}</h2>
              {t.about.paragraphs.map((p, i) => (
                <p key={i} className="mb-4 text-lg text-slate-300">
                  {p}
                </p>
              ))}
            </div>
            <div className="grid gap-4">
              {t.about.facts.map((f) => (
                <div key={f.label} className="rounded-3xl border border-slate-800 bg-slate-900/70 p-6">
                  <p className="text-3xl font-extrabold text-white">{f.value}</p>
                  <p className="mt-1 text-slate-400">{f.label}</p>
                </div>
              ))}
            </div>
          </div>
        </section>

        {/* FAQ */}
        <section id="faq" className="px-5 py-20 lg:px-8">
          <div className="mx-auto max-w-3xl">
            <SectionTitle eyebrow={t.faq.eyebrow} title={t.faq.title} />
            <div className="space-y-3">
              {t.faq.items.map((f, i) => (
                <div key={i} className="rounded-2xl border border-slate-800 bg-slate-900/60">
                  <button onClick={() => setOpenFaq(openFaq === i ? null : i)} className="flex w-full items-center justify-between gap-4 p-5 text-left font-semibold text-white" aria-expanded={openFaq === i}>
                    {f.q}
                    <span className="text-sky-300">{openFaq === i ? '−' : '+'}</span>
                  </button>
                  {openFaq === i && <p className="px-5 pb-5 text-slate-300">{f.a}</p>}
                </div>
              ))}
            </div>
          </div>
        </section>

        {/* Contact */}
        <section id="contact" className="px-5 py-20 lg:px-8">
          <div className="mx-auto max-w-5xl">
            <SectionTitle eyebrow={t.contact.eyebrow} title={t.contact.title} subtitle={t.contact.subtitle} />
            <div className="grid gap-8 lg:grid-cols-5">
              <form onSubmit={submit} className="space-y-4 rounded-3xl border border-slate-800 bg-slate-900/70 p-7 lg:col-span-3">
                {(['name', 'business', 'town'] as const).map((k) => (
                  <label key={k} className="block">
                    <span className="mb-1.5 block text-sm font-medium text-slate-300">{t.contact[k]}</span>
                    <input
                      required={k === 'name'}
                      value={form[k]}
                      onChange={(e) => setForm({ ...form, [k]: e.target.value })}
                      className="w-full rounded-xl border border-slate-700 bg-slate-950 px-4 py-3 text-white outline-none focus:border-sky-400"
                    />
                  </label>
                ))}
                <label className="block">
                  <span className="mb-1.5 block text-sm font-medium text-slate-300">{t.contact.interest}</span>
                  <select value={form.interest} onChange={(e) => setForm({ ...form, interest: e.target.value })} className="w-full rounded-xl border border-slate-700 bg-slate-950 px-4 py-3 text-white outline-none focus:border-sky-400">
                    <option value="">—</option>
                    {t.contact.interestOptions.map((o) => (
                      <option key={o}>{o}</option>
                    ))}
                  </select>
                </label>
                <label className="block">
                  <span className="mb-1.5 block text-sm font-medium text-slate-300">{t.contact.message}</span>
                  <textarea rows={4} value={form.message} onChange={(e) => setForm({ ...form, message: e.target.value })} className="w-full rounded-xl border border-slate-700 bg-slate-950 px-4 py-3 text-white outline-none focus:border-sky-400" />
                </label>
                <button type="submit" className="flex w-full items-center justify-center gap-2 rounded-full bg-green-500 px-6 py-4 font-semibold text-slate-950 transition-transform hover:scale-[1.02]">
                  <WaIcon /> {t.contact.send}
                </button>
                <p className="text-center text-xs text-slate-400">{t.contact.note}</p>
              </form>
              <div className="space-y-4 lg:col-span-2">
                <p className="text-sm font-semibold uppercase tracking-wider text-slate-400">{t.contact.or}</p>
                <a href={`tel:+${PHONE_WA}`} className="block rounded-3xl border border-slate-800 bg-slate-900/70 p-6 hover:border-sky-400">
                  <p className="text-sm text-slate-400">{t.contact.callUs}</p>
                  <p className="mt-1 text-xl font-bold text-white">{PHONE_DISPLAY}</p>
                </a>
                <a href={`mailto:${EMAIL}`} className="block rounded-3xl border border-slate-800 bg-slate-900/70 p-6 hover:border-sky-400">
                  <p className="text-sm text-slate-400">{t.contact.emailUs}</p>
                  <p className="mt-1 text-xl font-bold text-white">{EMAIL}</p>
                </a>
                <div className="rounded-3xl border border-slate-800 bg-slate-900/70 p-6">
                  <p className="text-slate-300">{t.footer.area}</p>
                </div>
              </div>
            </div>
          </div>
        </section>
      </main>
      )}

      <footer className="border-t border-slate-800 px-5 py-10 lg:px-8">
        <div className="mx-auto flex max-w-6xl flex-col items-center justify-between gap-4 text-sm text-slate-400 md:flex-row">
          <div>
            <p className="font-bold text-white">PureGrid</p>
            <p>{t.footer.tagline}</p>
          </div>
          <div className="text-center md:text-right">
            <p>
              {PHONE_DISPLAY} · {EMAIL}
            </p>
            <p>
              © {new Date().getFullYear()} PureGrid. {t.footer.rights}
            </p>
            <p className="mt-2 space-x-4">
              <a href="#aviso-legal" className="hover:text-sky-300">{lang === 'es' ? 'Aviso legal' : 'Legal notice'}</a>
              <a href="#privacidad" className="hover:text-sky-300">{lang === 'es' ? 'Privacidad' : 'Privacy'}</a>
              <a href="#cookies" className="hover:text-sky-300">Cookies</a>
            </p>
          </div>
        </div>
      </footer>

      <a
        href={waLink(t.waFloat)}
        target="_blank"
        rel="noopener noreferrer"
        aria-label="WhatsApp"
        className="fixed bottom-5 right-5 z-50 flex h-14 w-14 items-center justify-center rounded-full bg-green-500 text-white shadow-2xl shadow-green-500/40 transition-transform hover:scale-110"
      >
        <WaIcon className="h-7 w-7" />
      </a>
    </div>
  );
}
