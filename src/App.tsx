import { useEffect, useState } from 'react';
import { content, EMAIL, Lang, PHONE_DISPLAY, PHONE_WA, waLink } from './content';
import Legal, { LegalPage } from './Legal';
import examples from './examples.json';

const LEGAL_PAGES: LegalPage[] = ['aviso-legal', 'privacidad', 'cookies'];
const readRoute = () => window.location.hash.replace('#', '');

const WaIcon = ({ className = 'w-4 h-4' }: { className?: string }) => (
  <svg className={className} fill="currentColor" viewBox="0 0 24 24" aria-hidden="true">
    <path d="M17.47 14.38c-.3-.15-1.76-.87-2.03-.97-.27-.1-.47-.15-.67.15-.2.3-.77.97-.94 1.16-.17.2-.35.22-.64.08-.3-.15-1.26-.46-2.39-1.48-.88-.79-1.48-1.76-1.65-2.06-.17-.3-.02-.46.13-.6.13-.14.3-.35.45-.52.15-.17.2-.3.3-.5.1-.2.05-.37-.03-.52-.07-.15-.67-1.61-.91-2.2-.24-.58-.49-.5-.67-.51h-.57c-.2 0-.52.07-.79.37-.27.3-1.04 1.02-1.04 2.48s1.06 2.88 1.21 3.07c.15.2 2.1 3.2 5.08 4.49.71.31 1.26.49 1.69.63.71.22 1.36.19 1.87.12.57-.09 1.76-.72 2.01-1.41.25-.7.25-1.29.17-1.41-.07-.13-.27-.2-.57-.35M12.05 21.79h-.01a9.87 9.87 0 01-5.03-1.38l-.36-.21-3.74.98 1-3.65-.24-.37a9.86 9.86 0 01-1.51-5.26c0-5.45 4.44-9.88 9.89-9.88a9.83 9.83 0 019.88 9.89c0 5.45-4.44 9.88-9.88 9.88m8.41-18.3A11.82 11.82 0 0012.05 0C5.5 0 .16 5.34.16 11.89c0 2.1.55 4.14 1.59 5.95L.06 24l6.3-1.65a11.88 11.88 0 005.68 1.45h.01c6.55 0 11.89-5.34 11.89-11.89 0-3.18-1.24-6.16-3.48-8.41z" />
  </svg>
);

const Arrow = ({ className = 'h-4 w-4' }: { className?: string }) => (
  <svg className={className} fill="none" stroke="currentColor" strokeWidth={1.5} viewBox="0 0 24 24" aria-hidden="true">
    <path strokeLinecap="round" strokeLinejoin="round" d="M5 12h14M13 6l6 6-6 6" />
  </svg>
);

export function Mark({ light = false, className = 'h-9 w-9' }: { light?: boolean; className?: string }) {
  const accent = light ? '#e2cfa8' : '#9a7b4f';
  return (
    <svg viewBox="0 0 64 64" fill="none" stroke="currentColor" strokeWidth={1.6} className={className} aria-hidden="true">
      <rect x="2" y="2" width="60" height="60" />
      <path d="M17 2V62M32 2V62M47 2V62M2 17H62M2 32H62M2 47H62" strokeOpacity={0.28} />
      <path d="M17 62V17H24A15 15 0 0 1 24 47H17" stroke={accent} strokeWidth={3} strokeLinecap="square" />
      <path d="M57.6 36.4A15 15 0 1 0 62 47H49" stroke={accent} strokeWidth={3} strokeLinecap="square" />
    </svg>
  );
}

export function Wordmark({ light = false }: { light?: boolean }) {
  return (
    <span className={`flex items-center gap-3.5 ${light ? 'text-ivory' : 'text-ink'}`}>
      <Mark light={light} />
      <span className="font-serif text-[22px] font-medium uppercase tracking-[0.32em]">Puregrid</span>
    </span>
  );
}

function Heading({ eyebrow, title, intro }: { eyebrow: string; title: string; intro?: string }) {
  return (
    <div className="mb-14 max-w-3xl">
      <p className="eyebrow mb-5 text-brass">{eyebrow}</p>
      <h2 className="font-serif text-4xl font-medium leading-[1.08] text-ink md:text-6xl">{title}</h2>
      {intro && <p className="mt-5 text-lg leading-relaxed text-muted">{intro}</p>}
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
  const nav = (navigator.language || 'es').toLowerCase();
  return nav.startsWith('es') || nav.startsWith('ca') ? 'es' : 'en';
}

export default function App() {
  const [lang, setLang] = useState<Lang>(getInitialLang);
  const [scrolled, setScrolled] = useState(false);
  const [menuOpen, setMenuOpen] = useState(false);
  const [openFaq, setOpenFaq] = useState<number | null>(null);
  const [route, setRoute] = useState<string>(readRoute);
  const [form, setForm] = useState({ name: '', business: '', town: '', interest: '', message: '' });
  const t = content[lang];
  const legal = LEGAL_PAGES.includes(route as LegalPage) ? (route as LegalPage) : null;
  const solid = scrolled || !!legal || menuOpen;
  const light = !solid;

  useEffect(() => {
    document.documentElement.lang = lang;
    try {
      localStorage.setItem('pg-lang', lang);
    } catch {
      /* storage unavailable */
    }
  }, [lang]);

  useEffect(() => {
    const onScroll = () => setScrolled(window.scrollY > 40);
    const onHash = () => {
      setRoute(readRoute());
      if (LEGAL_PAGES.includes(readRoute() as LegalPage)) window.scrollTo(0, 0);
    };
    onScroll();
    window.addEventListener('scroll', onScroll);
    window.addEventListener('hashchange', onHash);
    return () => {
      window.removeEventListener('scroll', onScroll);
      window.removeEventListener('hashchange', onHash);
    };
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
    ['ejemplos', t.nav.examples],
    ['packages', t.nav.packages],
    ['work', t.nav.work],
    ['about', t.nav.about],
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

  const fieldCls = 'mt-1 w-full border-0 border-b border-ivory/25 bg-transparent px-0 py-3 text-ivory outline-none transition-colors focus:border-[#d8c39e]';

  return (
    <div className="min-h-screen bg-paper font-sans text-ink">
      <header className={`fixed inset-x-0 top-0 z-50 transition-all duration-500 ${solid ? 'border-b border-line bg-paper/95 backdrop-blur' : 'bg-gradient-to-b from-black/45 to-transparent'}`}>
        <div className="mx-auto flex max-w-7xl items-center justify-between px-6 py-5 lg:px-10">
          <button onClick={() => go('home')} aria-label="PureGrid">
            <Wordmark light={light} />
          </button>
          <nav className="hidden items-center gap-9 lg:flex">
            {navItems.map(([id, label]) => (
              <button key={id} onClick={() => go(id)} className={`text-[12px] font-medium tracking-[0.16em] uppercase transition-colors ${light ? 'text-ivory/90 hover:text-ivory' : 'text-ink/75 hover:text-brass'}`}>
                {label}
              </button>
            ))}
          </nav>
          <div className="flex items-center gap-6">
            <div className={`flex items-center gap-2 text-xs font-medium tracking-[0.15em] ${light ? 'text-ivory/70' : 'text-muted'}`}>
              {(['es', 'en'] as Lang[]).map((l, i) => (
                <span key={l} className="flex items-center gap-2">
                  {i > 0 && <span className="opacity-40">/</span>}
                  <button onClick={() => setLang(l)} aria-pressed={lang === l} className={`uppercase transition-colors ${lang === l ? (light ? 'text-ivory' : 'text-ink') : 'hover:text-brass'}`}>
                    {l}
                  </button>
                </span>
              ))}
            </div>
            <button
              onClick={() => go('contact')}
              className={`hidden border px-5 py-2.5 text-[11px] font-semibold tracking-[0.2em] uppercase transition-colors sm:block ${light ? 'border-ivory/70 text-ivory hover:bg-ivory hover:text-ink' : 'border-ink text-ink hover:bg-ink hover:text-ivory'}`}
            >
              {t.nav.contact}
            </button>
            <button onClick={() => setMenuOpen(!menuOpen)} className={`lg:hidden ${light ? 'text-ivory' : 'text-ink'}`} aria-label="Menu">
              <svg className="h-6 w-6" fill="none" stroke="currentColor" strokeWidth={1.5} viewBox="0 0 24 24">
                <path strokeLinecap="round" d={menuOpen ? 'M6 18L18 6M6 6l12 12' : 'M4 9h16M4 15h16'} />
              </svg>
            </button>
          </div>
        </div>
        {menuOpen && (
          <nav className="flex flex-col border-t border-line bg-paper px-6 pb-6 lg:hidden">
            {[...navItems, ['contact', t.nav.contact] as [string, string]].map(([id, label]) => (
              <button key={id} onClick={() => go(id)} className="border-b border-line py-4 text-left font-serif text-2xl text-ink">
                {label}
              </button>
            ))}
          </nav>
        )}
      </header>

      {legal ? (
        <main className="bg-paper">
          <Legal page={legal} backLabel={lang === 'es' ? 'Volver al inicio' : 'Back to home'} />
        </main>
      ) : (
        <main>
          <section id="home" className="relative flex min-h-[92vh] items-end overflow-hidden bg-night">
            <img src="/img/hero.webp" alt="" className="absolute inset-0 h-full w-full object-cover object-[70%_center]" />
            <div className="absolute inset-0 bg-gradient-to-r from-black/70 via-black/35 to-black/5" />
            <div className="absolute inset-x-0 bottom-0 h-1/3 bg-gradient-to-t from-black/50 to-transparent" />
            <div className="relative mx-auto w-full max-w-7xl px-6 pb-20 pt-40 lg:px-10 lg:pb-28">
              <p className="eyebrow rise mb-6 text-ivory/80">{t.hero.eyebrow}</p>
              <h1 className="rise-2 max-w-3xl font-serif text-5xl font-medium leading-[1.02] text-ivory md:text-7xl lg:text-[5.5rem]">
                {t.hero.title1}
                <span className="block italic text-[#e9dcc4]">{t.hero.title2}</span>
              </h1>
              <p className="rise-3 mt-8 max-w-xl text-lg leading-relaxed text-ivory/85">{t.hero.subtitle}</p>
              <div className="rise-3 mt-10 flex flex-col gap-5 sm:flex-row sm:items-center sm:gap-8">
                <button onClick={() => go('packages')} className="inline-flex items-center justify-center gap-3 bg-ivory px-8 py-4 text-[12px] font-semibold tracking-[0.2em] text-ink uppercase transition-colors hover:bg-white">
                  {t.hero.ctaPrimary} <Arrow />
                </button>
                <a href={waLink(t.hero.waText)} target="_blank" rel="noopener noreferrer" className="inline-flex items-center gap-2 text-[12px] font-medium tracking-[0.16em] text-ivory uppercase underline decoration-ivory/40 underline-offset-8 hover:decoration-ivory">
                  <WaIcon /> {t.hero.ctaSecondary}
                </a>
              </div>
            </div>
          </section>

          <section className="border-b border-line bg-ivory">
            <div className="mx-auto grid max-w-7xl divide-y divide-line px-6 md:grid-cols-3 md:divide-x md:divide-y-0 lg:px-10">
              {t.hero.badges.map((b) => (
                <p key={b} className="py-7 text-center font-serif text-xl italic text-ink md:py-9">
                  {b}
                </p>
              ))}
            </div>
          </section>

          <section id="services" className="px-6 py-24 lg:px-10 lg:py-32">
            <div className="mx-auto max-w-7xl">
              <Heading eyebrow={t.problem.eyebrow} title={t.problem.title} />
              <div className="grid gap-px border border-line bg-line md:grid-cols-3">
                {t.problem.items.map((it, i) => (
                  <div key={i} className="bg-paper p-8 md:p-10">
                    <p className="font-serif text-5xl text-brass/70">0{i + 1}</p>
                    <h3 className="mt-6 font-serif text-2xl font-medium leading-snug text-ink">{it.title}</h3>
                    <p className="mt-4 leading-relaxed text-muted">{it.text}</p>
                  </div>
                ))}
              </div>
            </div>
          </section>

          {/* Examples */}
          <section id="ejemplos" className="overflow-hidden px-6 py-24 lg:px-10 lg:py-32">
            <div className="mx-auto max-w-7xl">
              <div className="flex flex-col justify-between gap-6 md:flex-row md:items-end">
                <Heading eyebrow={t.examples.eyebrow} title={t.examples.title} intro={t.examples.subtitle} />
              </div>
              <div className="-mx-6 flex snap-x snap-mandatory scroll-px-6 gap-8 overflow-x-auto px-6 pb-6 lg:scroll-px-10 [scrollbar-width:thin] lg:-mx-10 lg:px-10">
                {examples.map((ex) => (
                  <div key={ex.slug} className="w-[230px] flex-none snap-start sm:w-[250px]">
                    <a href={`/ejemplos/${ex.slug}/`} target="_blank" rel="noopener" className="group block" aria-label={`${ex.brand} · ${t.examples.live}`}>
                      <div className="relative rounded-[2.4rem] bg-ink p-[9px] shadow-[0_30px_60px_-25px_rgba(22,24,29,0.45)] transition-transform duration-500 group-hover:-translate-y-2">
                        <div className="absolute left-1/2 top-[13px] z-10 h-[18px] w-[76px] -translate-x-1/2 rounded-full bg-ink" />
                        <div className="overflow-hidden rounded-[1.9rem] bg-paper">
                          <img src={`/img/ejemplos/${ex.slug}.webp`} alt={`${ex.brand}: ${ex.title}`} loading="lazy" width={540} height={1169} className="block aspect-[390/844] w-full object-cover object-top" />
                        </div>
                      </div>
                    </a>
                    <p className="eyebrow mt-6" style={{ color: ex.accent }}>{ex.sector}</p>
                    <h3 className="mt-2 font-serif text-2xl text-ink">{ex.brand}</h3>
                    <a href={`/ejemplos/${ex.slug}/`} target="_blank" rel="noopener" className="mt-4 inline-flex items-center gap-2 border-b border-ink pb-1 text-[12px] font-semibold tracking-[0.16em] text-ink uppercase transition-colors hover:border-brass hover:text-brass">
                      {t.examples.live} <Arrow />
                    </a>
                  </div>
                ))}
              </div>
              <p className="mt-6 text-sm text-muted">{t.examples.note}</p>
            </div>
          </section>


          <section id="packages" className="bg-ivory px-6 py-24 lg:px-10 lg:py-32">
            <div className="mx-auto max-w-7xl">
              <Heading eyebrow={t.packages.eyebrow} title={t.packages.title} intro={t.packages.subtitle} />
              <div className="grid gap-6 lg:grid-cols-3">
                {t.packages.items.map((p) => (
                  <article key={p.id} className={`flex flex-col border p-9 ${p.highlight ? 'border-ink bg-ink text-ivory' : 'border-line bg-paper'}`}>
                    <p className={`eyebrow ${p.highlight ? 'text-[#d8c39e]' : 'text-brass'}`}>{p.tagline}</p>
                    <h3 className={`mt-5 font-serif text-3xl font-medium ${p.highlight ? 'text-ivory' : 'text-ink'}`}>{p.name}</h3>
                    <div className={`mt-6 flex items-baseline gap-3 border-b pb-8 ${p.highlight ? 'border-ivory/20' : 'border-line'}`}>
                      <span className="font-serif text-5xl">{p.price}</span>
                      <span className={`text-sm ${p.highlight ? 'text-ivory/60' : 'text-muted'}`}>{p.priceNote}</span>
                    </div>
                    <ul className="mt-8 flex-1 space-y-4">
                      {p.features.map((f) => (
                        <li key={f} className={`flex gap-3 text-[15px] leading-relaxed ${p.highlight ? 'text-ivory/85' : 'text-ink/80'}`}>
                          <span className={`mt-3 h-px w-4 flex-shrink-0 ${p.highlight ? 'bg-[#d8c39e]' : 'bg-brass'}`} />
                          {f}
                        </li>
                      ))}
                    </ul>
                    <a
                      href={waLink(t.packages.waText(p.name))}
                      target="_blank"
                      rel="noopener noreferrer"
                      className={`mt-10 inline-flex items-center justify-center gap-3 px-6 py-4 text-[12px] font-semibold tracking-[0.2em] uppercase transition-colors ${p.highlight ? 'bg-ivory text-ink hover:bg-white' : 'border border-ink text-ink hover:bg-ink hover:text-ivory'}`}
                    >
                      {p.cta} <Arrow />
                    </a>
                  </article>
                ))}
              </div>
              <div className="mt-6 flex flex-col gap-6 border border-line bg-paper p-8 md:flex-row md:items-center md:justify-between md:p-9">
                <div className="max-w-2xl">
                  <p className="eyebrow text-brass">{t.packages.care.name}</p>
                  <p className="mt-3 font-serif text-3xl text-ink">{t.packages.care.price}</p>
                  <p className="mt-2 leading-relaxed text-muted">{t.packages.care.text}</p>
                </div>
                <a href={waLink(t.packages.waText(t.packages.care.name))} target="_blank" rel="noopener noreferrer" className="inline-flex flex-none items-center justify-center gap-3 border border-ink px-6 py-4 text-[12px] font-semibold tracking-[0.2em] text-ink uppercase transition-colors hover:bg-ink hover:text-ivory">
                  {t.packages.care.cta} <Arrow />
                </a>
              </div>
              <p className="mt-8 text-sm text-muted">{t.packages.vat}</p>
            </div>
          </section>

          <section className="px-6 py-24 lg:px-10 lg:py-32">
            <div className="mx-auto grid max-w-7xl items-center gap-14 lg:grid-cols-2 lg:gap-20">
              <div className="relative">
                <div className="absolute -bottom-5 -right-5 hidden h-full w-full border border-brass/40 lg:block" />
                <img src="/img/studio.webp" alt="" loading="lazy" className="relative aspect-[4/5] w-full object-cover" />
              </div>
              <div>
                <Heading eyebrow={t.process.eyebrow} title={t.process.title} />
                <ol className="border-t border-line">
                  {t.process.steps.map((s, i) => (
                    <li key={i} className="grid grid-cols-[3rem_1fr] gap-4 border-b border-line py-6">
                      <span className="font-serif text-2xl text-brass">0{i + 1}</span>
                      <div>
                        <h3 className="font-serif text-2xl text-ink">{s.title}</h3>
                        <p className="mt-2 leading-relaxed text-muted">{s.text}</p>
                      </div>
                    </li>
                  ))}
                </ol>
              </div>
            </div>
          </section>

          <section id="work" className="bg-ivory px-6 py-24 lg:px-10 lg:py-32">
            <div className="mx-auto max-w-7xl">
              <Heading eyebrow={t.work.eyebrow} title={t.work.title} intro={t.work.subtitle} />
              <div className="border-t border-ink/80">
                {t.work.items.map((w, i) => {
                  const row = (
                    <div className="grid items-baseline gap-3 py-8 md:grid-cols-[4rem_1.2fr_1.6fr_auto] md:gap-8">
                      <span className="font-serif text-lg text-brass">0{i + 1}</span>
                      <div>
                        <h3 className="font-serif text-3xl text-ink transition-colors group-hover:text-brass">{w.name}</h3>
                        <p className="eyebrow mt-2 text-muted">{w.type}</p>
                      </div>
                      <p className="leading-relaxed text-muted">{w.text}</p>
                      <span className="hidden text-ink md:block">{w.url ? <Arrow className="h-5 w-5 transition-transform group-hover:translate-x-1" /> : <span className="eyebrow text-muted">{w.tag}</span>}</span>
                    </div>
                  );
                  return w.url ? (
                    <a key={w.name} href={w.url} target="_blank" rel="noopener noreferrer" className="group block border-b border-line" aria-label={`${w.name} · ${t.work.visit}`}>
                      {row}
                    </a>
                  ) : (
                    <div key={w.name} className="border-b border-line">
                      {row}
                    </div>
                  );
                })}
              </div>
            </div>
          </section>

          <section id="about" className="px-6 py-24 lg:px-10 lg:py-32">
            <div className="mx-auto grid max-w-7xl gap-14 lg:grid-cols-12 lg:gap-20">
              <div className="lg:col-span-7">
                <p className="eyebrow mb-5 text-brass">{t.about.eyebrow}</p>
                <h2 className="font-serif text-4xl font-medium text-ink md:text-6xl">{t.about.title}</h2>
                <div className="mt-8 space-y-5">
                  {t.about.paragraphs.map((p, i) => (
                    <p key={i} className={`leading-relaxed ${i === 0 ? 'font-serif text-2xl text-ink md:text-[1.7rem] md:leading-snug' : 'text-lg text-muted'}`}>
                      {p}
                    </p>
                  ))}
                </div>
                <dl className="mt-12 grid grid-cols-1 border-t border-line sm:grid-cols-3">
                  {t.about.facts.map((f) => (
                    <div key={f.label} className="border-b border-line py-6 sm:border-b-0 sm:pr-6">
                      <dt className="font-serif text-3xl text-ink">{f.value}</dt>
                      <dd className="mt-1 text-sm text-muted">{f.label}</dd>
                    </div>
                  ))}
                </dl>
              </div>
              <div className="lg:col-span-5">
                <figure className="relative">
                  <div className="absolute -bottom-5 -left-5 hidden h-full w-full border border-brass/40 lg:block" />
                  <img src="/img/lachlan.webp" srcSet="/img/lachlan-sm.webp 640w, /img/lachlan.webp 1168w" sizes="(max-width: 1024px) 100vw, 40vw" width={1168} height={880} alt="Lachlan Richardson, PureGrid, reunido con clientes" loading="lazy" className="relative aspect-[4/3] w-full object-cover object-[45%_center]" />
                  <figcaption className="eyebrow mt-4 text-muted">Lachlan Richardson · Moraira</figcaption>
                </figure>
              </div>
            </div>
          </section>

          <section id="faq" className="bg-ivory px-6 py-24 lg:px-10 lg:py-32">
            <div className="mx-auto grid max-w-7xl gap-12 lg:grid-cols-12">
              <div className="lg:col-span-4">
                <Heading eyebrow={t.faq.eyebrow} title={t.faq.title} />
              </div>
              <div className="border-t border-ink/80 lg:col-span-8">
                {t.faq.items.map((f, i) => (
                  <div key={i} className="border-b border-line">
                    <button onClick={() => setOpenFaq(openFaq === i ? null : i)} className="flex w-full items-center justify-between gap-6 py-6 text-left" aria-expanded={openFaq === i}>
                      <span className="font-serif text-2xl text-ink">{f.q}</span>
                      <span className="text-2xl font-light text-brass">{openFaq === i ? '−' : '+'}</span>
                    </button>
                    {openFaq === i && <p className="max-w-2xl pb-7 text-lg leading-relaxed text-muted">{f.a}</p>}
                  </div>
                ))}
              </div>
            </div>
          </section>

          <section id="contact" className="bg-night px-6 py-24 text-ivory lg:px-10 lg:py-32">
            <div className="mx-auto grid max-w-7xl gap-16 lg:grid-cols-12">
              <div className="lg:col-span-5">
                <p className="eyebrow mb-5 text-[#d8c39e]">{t.contact.eyebrow}</p>
                <h2 className="font-serif text-4xl font-medium leading-tight md:text-6xl">{t.contact.title}</h2>
                <p className="mt-6 text-lg text-ivory/70">{t.contact.subtitle}</p>
                <div className="mt-12 space-y-8">
                  <a href={`tel:+${PHONE_WA}`} className="block">
                    <p className="eyebrow text-ivory/50">{t.contact.callUs}</p>
                    <p className="mt-2 font-serif text-3xl hover:text-[#e9dcc4]">{PHONE_DISPLAY}</p>
                  </a>
                  <a href={`mailto:${EMAIL}`} className="block">
                    <p className="eyebrow text-ivory/50">{t.contact.emailUs}</p>
                    <p className="mt-2 font-serif text-3xl hover:text-[#e9dcc4]">{EMAIL}</p>
                  </a>
                  <p className="text-ivory/60">{t.footer.area}</p>
                </div>
              </div>
              <form onSubmit={submit} className="space-y-7 lg:col-span-6 lg:col-start-7">
                {(['name', 'business', 'town'] as const).map((k) => (
                  <label key={k} className="block">
                    <span className="eyebrow text-ivory/55">{t.contact[k]}</span>
                    <input required={k === 'name'} value={form[k]} onChange={(e) => setForm({ ...form, [k]: e.target.value })} className={fieldCls} />
                  </label>
                ))}
                <label className="block">
                  <span className="eyebrow text-ivory/55">{t.contact.interest}</span>
                  <select value={form.interest} onChange={(e) => setForm({ ...form, interest: e.target.value })} className={`${fieldCls} [&>option]:text-ink`}>
                    <option value="">—</option>
                    {t.contact.interestOptions.map((o) => (
                      <option key={o}>{o}</option>
                    ))}
                  </select>
                </label>
                <label className="block">
                  <span className="eyebrow text-ivory/55">{t.contact.message}</span>
                  <textarea rows={3} value={form.message} onChange={(e) => setForm({ ...form, message: e.target.value })} className={`${fieldCls} resize-none`} />
                </label>
                <button type="submit" className="inline-flex w-full items-center justify-center gap-3 bg-ivory px-8 py-5 text-[12px] font-semibold tracking-[0.2em] text-ink uppercase transition-colors hover:bg-white sm:w-auto">
                  <WaIcon /> {t.contact.send}
                </button>
                <p className="text-sm text-ivory/50">{t.contact.note}</p>
              </form>
            </div>
          </section>
        </main>
      )}

      <footer className="border-t border-line bg-paper px-6 py-14 lg:px-10">
        <div className="mx-auto flex max-w-7xl flex-col gap-10 md:flex-row md:items-end md:justify-between">
          <div>
            <Wordmark />
            <p className="mt-4 max-w-sm text-muted">{t.footer.tagline}</p>
          </div>
          <div className="space-y-2 text-sm text-muted md:text-right">
            <p>
              {PHONE_DISPLAY} · {EMAIL}
            </p>
            <p className="space-x-5">
              <a href="#aviso-legal" className="hover:text-ink">{lang === 'es' ? 'Aviso legal' : 'Legal notice'}</a>
              <a href="#privacidad" className="hover:text-ink">{lang === 'es' ? 'Privacidad' : 'Privacy'}</a>
              <a href="#cookies" className="hover:text-ink">Cookies</a>
            </p>
            <p>
              © {new Date().getFullYear()} PureGrid. {t.footer.rights}
            </p>
          </div>
        </div>
      </footer>

      <a href={waLink(t.waFloat)} target="_blank" rel="noopener noreferrer" aria-label="WhatsApp" className="fixed bottom-6 right-6 z-50 flex items-center justify-center rounded-full bg-ink p-3.5 text-ivory shadow-xl shadow-black/20 transition-transform hover:scale-105">
        <WaIcon className="h-6 w-6" />
      </a>
    </div>
  );
}
