import { EMAIL, PHONE_DISPLAY } from './content';

// Titular de la web. Rellena LEGAL_NIF con tu NIF/NIE (obligatorio por la LSSI).
export const LEGAL_NAME = 'Lachlan Lowrie Richardson';
export const LEGAL_NIF = '';
export const LEGAL_CITY = 'Moraira (Teulada), Alicante, España';

export type LegalPage = 'aviso-legal' | 'privacidad' | 'cookies';

const H = ({ children }: { children: React.ReactNode }) => <h2 className="mt-10 mb-3 font-serif text-2xl font-medium text-ink">{children}</h2>;
const P = ({ children }: { children: React.ReactNode }) => <p className="mb-3 leading-relaxed text-muted">{children}</p>;

function Owner() {
  return (
    <ul className="mb-3 list-disc space-y-1 pl-6 text-muted">
      <li>Titular: {LEGAL_NAME} (PureGrid)</li>
      {LEGAL_NIF && <li>NIF/NIE: {LEGAL_NIF}</li>}
      <li>Domicilio: {LEGAL_CITY}</li>
      <li>Email: {EMAIL}</li>
      <li>Teléfono: {PHONE_DISPLAY}</li>
    </ul>
  );
}

const pages: Record<LegalPage, { title: string; body: React.ReactNode }> = {
  'aviso-legal': {
    title: 'Aviso legal',
    body: (
      <>
        <P>En cumplimiento de la Ley 34/2002, de Servicios de la Sociedad de la Información y de Comercio Electrónico (LSSI-CE), se informa de los datos del titular de este sitio web, puregrid.es:</P>
        <Owner />
        <H>Objeto</H>
        <P>Este sitio web ofrece información sobre los servicios de diseño web, optimización de perfiles de Google y marketing digital de PureGrid. El acceso es gratuito y no requiere registro.</P>
        <H>Propiedad intelectual</H>
        <P>Los textos, diseños, logotipos y código de este sitio son propiedad del titular o se usan con autorización. No se permite su reproducción sin consentimiento previo por escrito. Las marcas de terceros mencionadas pertenecen a sus respectivos propietarios.</P>
        <H>Responsabilidad</H>
        <P>El titular procura que la información sea correcta y actual, pero no garantiza la ausencia de errores ni se hace responsable del uso que se haga de ella. Los enlaces a sitios externos se ofrecen a título informativo; el titular no controla ni responde de sus contenidos.</P>
        <H>Precios</H>
        <P>Los precios mostrados son orientativos, no incluyen IVA y se confirman en un presupuesto por escrito antes de iniciar cualquier trabajo.</P>
        <H>Legislación aplicable</H>
        <P>Este aviso se rige por la legislación española. Para cualquier controversia, las partes se someten a los juzgados y tribunales que correspondan conforme a la normativa vigente.</P>
      </>
    ),
  },
  privacidad: {
    title: 'Política de privacidad',
    body: (
      <>
        <P>Esta política explica cómo se tratan los datos personales conforme al Reglamento (UE) 2016/679 (RGPD) y la Ley Orgánica 3/2018 (LOPDGDD).</P>
        <H>Responsable del tratamiento</H>
        <Owner />
        <H>Qué datos se tratan y para qué</H>
        <P>Los datos que nos facilitas al escribirnos por WhatsApp, teléfono o email (nombre, negocio, población, teléfono, email y el contenido de tu mensaje) se usan únicamente para responder a tu consulta, preparar presupuestos y, si llegamos a un acuerdo, prestar el servicio y facturarlo.</P>
        <P>El formulario de esta web no guarda datos en ningún servidor: solo abre WhatsApp con tu mensaje preparado. El envío lo decides tú desde tu WhatsApp.</P>
        <H>Base legal</H>
        <P>Tu consentimiento al contactarnos, la aplicación de medidas precontractuales a petición tuya y, en su caso, la ejecución del contrato y el cumplimiento de obligaciones legales (fiscales y contables).</P>
        <H>Conservación</H>
        <P>Las consultas que no terminan en contrato se conservan como máximo 12 meses. Los datos de clientes se conservan mientras dure la relación y después durante los plazos legales obligatorios.</P>
        <H>Destinatarios</H>
        <P>No se ceden datos a terceros salvo obligación legal. Usamos proveedores necesarios para prestar el servicio (por ejemplo, WhatsApp/Meta para mensajería, Google para el email y Brevo para el envío de correos), que tratan los datos con garantías adecuadas.</P>
        <H>Tus derechos</H>
        <P>Puedes ejercer tus derechos de acceso, rectificación, supresión, oposición, limitación y portabilidad escribiendo a {EMAIL}. Si consideras que no se han atendido correctamente, puedes reclamar ante la Agencia Española de Protección de Datos (www.aepd.es).</P>
      </>
    ),
  },
  cookies: {
    title: 'Política de cookies',
    body: (
      <>
        <P>Este sitio web no utiliza cookies de análisis, publicidad ni seguimiento.</P>
        <P>Solo se guarda en tu navegador (almacenamiento local) el idioma que eliges (español o inglés), para mostrarte la web en ese idioma en tu próxima visita. Es un dato técnico necesario para el funcionamiento que no te identifica y no se comparte con nadie.</P>
        <P>Al pulsar los botones de WhatsApp saldrás a la web o app de WhatsApp, que aplica su propia política de cookies y privacidad.</P>
        <P>Puedes borrar el almacenamiento local en cualquier momento desde la configuración de tu navegador.</P>
      </>
    ),
  },
};

export default function Legal({ page, backLabel }: { page: LegalPage; backLabel: string }) {
  const p = pages[page];
  return (
    <section className="px-6 pb-24 pt-36 lg:px-10">
      <div className="mx-auto max-w-3xl">
        <a href="#" className="eyebrow text-brass hover:text-ink">
          ← {backLabel}
        </a>
        <h1 className="mt-8 mb-2 font-serif text-5xl font-medium text-ink">{p.title}</h1>
        <p className="mb-8 text-sm text-muted">Última actualización: diciembre de 2026</p>
        {p.body}
      </div>
    </section>
  );
}
