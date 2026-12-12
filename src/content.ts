export type Lang = 'es' | 'en';

export const PHONE_DISPLAY = '+34 625 086 391';
export const PHONE_WA = '34625086391';
export const EMAIL = 'hello@puregrid.es';

export const waLink = (text: string) =>
  `https://wa.me/${PHONE_WA}?text=${encodeURIComponent(text)}`;

type Pkg = {
  id: string;
  name: string;
  price: string;
  priceNote: string;
  tagline: string;
  features: string[];
  cta: string;
  highlight?: boolean;
};

type Content = {
  nav: { services: string; examples: string; packages: string; work: string; about: string; faq: string; contact: string };
  hero: {
    eyebrow: string;
    title1: string;
    title2: string;
    subtitle: string;
    ctaPrimary: string;
    ctaSecondary: string;
    waText: string;
    badges: string[];
  };
  problem: { eyebrow: string; title: string; items: { title: string; text: string }[] };
  packages: { eyebrow: string; title: string; subtitle: string; vat: string; care: { name: string; price: string; text: string; cta: string }; items: Pkg[]; waText: (name: string) => string };
  examples: { eyebrow: string; title: string; subtitle: string; live: string; note: string };
  process: { eyebrow: string; title: string; steps: { title: string; text: string }[] };
  work: { eyebrow: string; title: string; subtitle: string; items: { name: string; type: string; text: string; url?: string; tag: string }[]; visit: string };
  about: { eyebrow: string; title: string; paragraphs: string[]; facts: { value: string; label: string }[] };
  faq: { eyebrow: string; title: string; items: { q: string; a: string }[] };
  contact: {
    eyebrow: string;
    title: string;
    subtitle: string;
    name: string;
    business: string;
    town: string;
    interest: string;
    interestOptions: string[];
    message: string;
    send: string;
    note: string;
    waIntro: string;
    or: string;
    callUs: string;
    emailUs: string;
  };
  footer: { tagline: string; area: string; rights: string };
  waFloat: string;
};

export const content: Record<Lang, Content> = {
  es: {
    nav: { services: 'Servicios', examples: 'Ejemplos', packages: 'Precios', work: 'Proyectos', about: 'Quién soy', faq: 'Preguntas', contact: 'Contacto' },
    hero: {
      eyebrow: 'Estudio digital · Marina Alta',
      title1: 'Una presencia digital',
      title2: 'a la altura de tu negocio',
      subtitle:
        'Webs, perfil de Google y reseñas para villas de alquiler, inmobiliarias, restaurantes, boutiques y clínicas de Moraira, Jávea, Calpe, Benissa y Dénia. Precio cerrado, trato directo y en tu idioma.',
      ctaPrimary: 'Ver servicios',
      ctaSecondary: 'Escríbeme por WhatsApp',
      waText: 'Hola Lachlan, he visto PureGrid y me gustaría más información.',
      badges: ['Precio cerrado', 'Webs listas en 5 días', 'Sin permanencia'],
    },
    problem: {
      eyebrow: 'Por qué importa',
      title: 'Tus clientes te buscan en el móvil antes de llamarte',
      items: [
        { title: 'Si no apareces en Google Maps, no existes', text: 'La mayoría de búsquedas locales terminan en el mapa. Un perfil completo, con fotos y reseñas, es lo primero que ven.' },
        { title: 'Una web lenta o anticuada resta confianza', text: 'Una página clara, rápida y en varios idiomas convierte visitas en llamadas, reservas y mensajes de WhatsApp.' },
        { title: 'Las reseñas venden por ti', text: 'Te ayudo a pedirlas de forma sencilla y constante, para que tu negocio destaque frente a la competencia de la zona.' },
      ],
    },
    packages: {
      eyebrow: 'Precios',
      title: 'Precios claros. Sin sorpresas.',
      subtitle: 'Elige el punto de partida. Todo se puede ampliar más adelante.',
      vat: 'Precios sin IVA. Después del primer año, dominio y alojamiento: 60 €/año.',
      care: { name: 'Plan de mantenimiento', price: '49 €/mes', text: 'Cambios cuando los necesites, publicaciones mensuales en Google, respuesta a reseñas e informe mensual. Opcional y sin permanencia.', cta: 'Me interesa' },
      waText: (name) => `Hola Lachlan, me interesa el paquete "${name}" de PureGrid.`,
      items: [
        {
          id: 'web',
          name: 'Web Express',
          price: '190 €',
          priceNote: 'precio de lanzamiento',
          tagline: 'Tu negocio online en 5 días.',
          features: [
            'Web de una página, rápida y adaptada al móvil',
            'Botones de llamada, WhatsApp y cómo llegar',
            'En español e inglés',
            'SEO local básico',
            'Dominio y alojamiento el primer año',
          ],
          cta: 'La quiero',
        },
        {
          id: 'bundle',
          name: 'Web + Google',
          price: '350 €',
          priceNote: 'ahorras 80 €',
          tagline: 'La combinación que más clientes trae.',
          features: [
            'Todo lo de Web Express',
            'Perfil de Empresa en Google completo y verificado',
            'Fotos, horarios, servicios y categorías optimizados',
            'Tarjeta QR y enlace para pedir reseñas',
            'Web y Google conectados entre sí',
          ],
          cta: 'Empezar',
          highlight: true,
        },
        {
          id: 'google',
          name: 'Google y Reseñas',
          price: '240 €',
          priceNote: 'pago único',
          tagline: 'Aparece en Google Maps y gana confianza.',
          features: [
            'Alta o revisión completa de tu Perfil de Empresa',
            'Verificación con Google',
            'Descripción en español e inglés',
            'Tarjeta QR y enlace para pedir reseñas',
            'Plantillas de respuesta a reseñas',
          ],
          cta: 'Lo quiero',
        },
      ],
    },
    examples: {
      eyebrow: 'Ejemplos',
      title: 'Webs pensadas para negocios de la Costa Blanca',
      subtitle: 'Siete ejemplos con marca PureGrid. Desliza, elige tu sector y ábrelo en vivo.',
      live: 'Ver ejemplo en vivo',
      note: 'Negocios ficticios creados por PureGrid como muestra.',
    },
    process: {
      eyebrow: 'Cómo trabajo',
      title: 'De la primera llamada a tu web online',
      steps: [
        { title: 'Charla de 15 minutos', text: 'Por WhatsApp, teléfono o en persona en la Marina Alta. Me cuentas tu negocio y tus objetivos.' },
        { title: 'Propuesta y precio cerrado', text: 'Te envío qué incluye, plazos y precio final. Sin letra pequeña.' },
        { title: 'Diseño y textos', text: 'Preparo la web o el perfil. Tú revisas y pides cambios.' },
        { title: 'Publicación y seguimiento', text: 'Lo dejamos online y te enseño a sacarle partido. Si eliges mantenimiento, yo me encargo del resto.' },
      ],
    },
    work: {
      eyebrow: 'Proyectos',
      title: 'Trabajo reciente',
      subtitle: 'Webs y tiendas que he diseñado y desarrollado.',
      visit: 'Ver web',
      items: [
        { name: 'Maison Lowrie', url: 'https://maisonlowrie.com', type: 'Tienda online de moda', text: 'Tienda Shopify de moda masculina: diseño, catálogo, pagos y marketing.', tag: 'E-commerce' },
        { name: '20Mae', url: 'https://twentymae.com', type: 'Marca de moda femenina', text: 'Lanzamiento de marca y tienda online con tema a medida.', tag: 'E-commerce' },
        { name: 'Solfy', type: 'Empresa de energía solar', text: 'Web de captación de clientes para instalaciones solares, con formularios y llamadas a la acción.', tag: 'Captación' },
        { name: 'Lavandería y servicios turísticos', type: 'Negocio propio en Grecia', text: 'Web, reservas y marketing local para nuestro negocio de servicios turísticos.', tag: 'Negocio local' },
      ],
    },
    about: {
      eyebrow: 'Quién soy',
      title: 'Hola, soy Lachlan',
      paragraphs: [
        'Crecí en Moraira y conozco bien a los negocios de la Marina Alta y a sus clientes, tanto locales como internacionales.',
        'Antes de PureGrid cogestioné un negocio de servicios para alojamientos turísticos en Grecia. Allí aprendí lo que de verdad necesita un negocio local: que suene el teléfono, que lleguen las reservas y que todo funcione sin complicaciones.',
        'Hoy diseño webs, perfiles de Google y campañas digitales, y uso automatizaciones con IA para que los negocios ahorren tiempo en tareas del día a día.',
      ],
      facts: [
        { value: 'ES · EN · IT', label: 'Idiomas' },
        { value: 'Trato directo', label: 'Hablas siempre conmigo' },
        { value: 'Marina Alta', label: 'Trabajo en la zona' },
      ],
    },
    faq: {
      eyebrow: 'Preguntas',
      title: 'Preguntas frecuentes',
      items: [
        { q: '¿Cuánto tarda una web?', a: 'Una Web Express está lista en unos 5 días desde que tengo tus textos y fotos.' },
        { q: '¿Tengo que firmar permanencia?', a: 'No. El mantenimiento es mensual y puedes cancelarlo cuando quieras.' },
        { q: '¿Y si no tengo fotos ni textos?', a: 'Te ayudo a redactar los textos en español e inglés y te oriento con las fotos.' },
        { q: '¿La web será mía?', a: 'Sí. El dominio y el contenido son tuyos.' },
        { q: '¿Trabajas solo en la Marina Alta?', a: 'Me centro en la zona porque me gusta conocer a mis clientes en persona, pero trabajo con negocios de toda España.' },
      ],
    },
    contact: {
      eyebrow: 'Contacto',
      title: 'Cuéntame sobre tu negocio',
      subtitle: 'Respondo personalmente, normalmente el mismo día.',
      name: 'Tu nombre',
      business: 'Nombre del negocio',
      town: 'Población',
      interest: 'Me interesa',
      interestOptions: ['Web Express', 'Web + Google', 'Google y Reseñas', 'Plan de mantenimiento', 'No lo sé todavía'],
      message: 'Mensaje (opcional)',
      send: 'Enviar por WhatsApp',
      note: 'Al enviar se abrirá WhatsApp con tu mensaje listo.',
      waIntro: 'Hola Lachlan, te escribo desde puregrid.es.',
      or: 'O si lo prefieres',
      callUs: 'Llámame',
      emailUs: 'Escríbeme',
    },
    footer: { tagline: 'Webs, Google y marketing digital para negocios locales.', area: 'Moraira · Marina Alta · Alicante', rights: 'Todos los derechos reservados.' },
    waFloat: 'Hola Lachlan, tengo una pregunta sobre PureGrid.',
  },
  en: {
    nav: { services: 'Services', examples: 'Examples', packages: 'Pricing', work: 'Work', about: 'About', faq: 'FAQ', contact: 'Contact' },
    hero: {
      eyebrow: 'Digital studio · Marina Alta',
      title1: 'A digital presence',
      title2: 'worthy of your business',
      subtitle:
        'Websites, Google profiles and reviews for villa rentals, estate agents, restaurants, boutiques and clinics in Moraira, Jávea, Calpe, Benissa and Dénia. Fixed prices, direct contact, in your language.',
      ctaPrimary: 'View services',
      ctaSecondary: 'Message me on WhatsApp',
      waText: 'Hi Lachlan, I saw PureGrid and would like more information.',
      badges: ['Fixed price', 'Websites ready in 5 days', 'No lock-in'],
    },
    problem: {
      eyebrow: 'Why it matters',
      title: 'Your customers search on their phone before they call',
      items: [
        { title: "If you're not on Google Maps, you don't exist", text: 'Most local searches end on the map. A complete profile with photos and reviews is the first thing people see.' },
        { title: 'A slow or dated website costs trust', text: 'A clear, fast, multilingual page turns visits into calls, bookings and WhatsApp messages.' },
        { title: 'Reviews sell for you', text: "I'll help you collect them simply and consistently, so you stand out from local competitors." },
      ],
    },
    packages: {
      eyebrow: 'Pricing',
      title: 'Clear prices. No surprises.',
      subtitle: 'Pick a starting point. Everything can grow later.',
      vat: 'Prices exclude VAT. After the first year, domain and hosting: €60/year.',
      care: { name: 'Care plan', price: '€49/month', text: 'Changes whenever you need them, monthly Google posts, review replies and a monthly report. Optional, no lock-in.', cta: "I'm interested" },
      waText: (name) => `Hi Lachlan, I'm interested in the PureGrid "${name}" package.`,
      items: [
        {
          id: 'web',
          name: 'Web Express',
          price: '€190',
          priceNote: 'launch price',
          tagline: 'Your business online in 5 days.',
          features: [
            'One-page website, fast and mobile-first',
            'Call, WhatsApp and directions buttons',
            'In English and Spanish',
            'Basic local SEO',
            'Domain and hosting for the first year',
          ],
          cta: 'I want this',
        },
        {
          id: 'bundle',
          name: 'Website + Google',
          price: '€350',
          priceNote: 'save €80',
          tagline: 'The combination that brings the most customers.',
          features: [
            'Everything in Web Express',
            'Complete, verified Google Business Profile',
            'Optimised photos, hours, services and categories',
            'QR card and link to collect reviews',
            'Website and Google linked together',
          ],
          cta: 'Get started',
          highlight: true,
        },
        {
          id: 'google',
          name: 'Google & Reviews',
          price: '€240',
          priceNote: 'one-off',
          tagline: 'Show up on Google Maps and build trust.',
          features: [
            'Set-up or full review of your Business Profile',
            'Verification with Google',
            'Description in English and Spanish',
            'QR card and link to collect reviews',
            'Review-reply templates',
          ],
          cta: 'I want this',
        },
      ],
    },
    examples: {
      eyebrow: 'Examples',
      title: 'Websites made for Costa Blanca businesses',
      subtitle: 'Seven PureGrid-branded examples. Swipe, pick your sector and open it live.',
      live: 'See example live',
      note: 'Fictional businesses created by PureGrid as samples.',
    },
    process: {
      eyebrow: 'How I work',
      title: 'From first chat to live website',
      steps: [
        { title: '15-minute chat', text: 'On WhatsApp, by phone or in person in the Marina Alta. Tell me about your business and goals.' },
        { title: 'Proposal and fixed price', text: "You get what's included, timings and the final price. No small print." },
        { title: 'Design and copy', text: 'I build the website or profile. You review and ask for changes.' },
        { title: 'Launch and follow-up', text: "We go live and I show you how to get the most out of it. With a care plan, I handle the rest." },
      ],
    },
    work: {
      eyebrow: 'Work',
      title: 'Recent work',
      subtitle: "Websites and shops I've designed and built.",
      visit: 'Visit site',
      items: [
        { name: 'Maison Lowrie', url: 'https://maisonlowrie.com', type: 'Fashion online store', text: "Shopify menswear store: design, catalogue, payments and marketing.", tag: 'E-commerce' },
        { name: '20Mae', url: 'https://twentymae.com', type: "Women's fashion brand", text: 'Brand launch and online store with a custom theme.', tag: 'E-commerce' },
        { name: 'Solfy', type: 'Solar energy company', text: 'Lead-generation website for solar installations, with forms and clear calls to action.', tag: 'Lead gen' },
        { name: 'Laundry & tourism services', type: 'My own business in Greece', text: 'Website, bookings and local marketing for our tourism services business.', tag: 'Local business' },
      ],
    },
    about: {
      eyebrow: 'About',
      title: "Hi, I'm Lachlan",
      paragraphs: [
        'I grew up in Moraira and know Marina Alta businesses and their customers well, both local and international.',
        'Before PureGrid I co-ran a service business for holiday accommodation in Greece. It taught me what a local business really needs: the phone ringing, bookings coming in and everything running smoothly.',
        'Today I build websites, Google profiles and digital campaigns, and use AI automations to save businesses time on everyday admin.',
      ],
      facts: [
        { value: 'EN · ES · IT', label: 'Languages' },
        { value: 'Direct contact', label: 'You always deal with me' },
        { value: 'Marina Alta', label: 'Working locally' },
      ],
    },
    faq: {
      eyebrow: 'FAQ',
      title: 'Frequently asked questions',
      items: [
        { q: 'How long does a website take?', a: 'A Web Express site is ready about 5 days after I have your text and photos.' },
        { q: 'Is there a lock-in contract?', a: 'No. The care plan is monthly and you can cancel any time.' },
        { q: "What if I don't have photos or text?", a: "I'll help write the copy in English and Spanish and guide you on photos." },
        { q: 'Will I own the website?', a: 'Yes. The domain and content are yours.' },
        { q: 'Do you only work in the Marina Alta?', a: 'I focus on the area because I like meeting clients in person, but I work with businesses across Spain.' },
      ],
    },
    contact: {
      eyebrow: 'Contact',
      title: 'Tell me about your business',
      subtitle: 'I reply personally, usually the same day.',
      name: 'Your name',
      business: 'Business name',
      town: 'Town',
      interest: "I'm interested in",
      interestOptions: ['Web Express', 'Website + Google', 'Google & Reviews', 'Care plan', 'Not sure yet'],
      message: 'Message (optional)',
      send: 'Send via WhatsApp',
      note: 'WhatsApp will open with your message ready to send.',
      waIntro: "Hi Lachlan, I'm writing from puregrid.es.",
      or: 'Or if you prefer',
      callUs: 'Call me',
      emailUs: 'Email me',
    },
    footer: { tagline: 'Websites, Google and digital marketing for local businesses.', area: 'Moraira · Marina Alta · Alicante', rights: 'All rights reserved.' },
    waFloat: 'Hi Lachlan, I have a question about PureGrid.',
  },
};
