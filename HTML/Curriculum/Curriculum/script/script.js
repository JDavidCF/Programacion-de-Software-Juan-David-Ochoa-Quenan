/*
  ================================================================
  script.js
  ================================================================
  Este archivo contiene la interactividad de la hoja de vida digital.

  Funcionalidades incluidas:
  1. Menú responsive para celulares.
  2. Cambio de tema claro / oscuro.
  3. Botón para imprimir o guardar como PDF.
  4. Copiar correo al portapapeles.
  5. Validación simple del formulario.
  6. Año actual automático en el footer.
  7. Animaciones cuando los elementos aparecen en pantalla.
  8. Enlace activo según la sección visible.
*/

/*
  ================================================================
  1. SELECCIÓN DE ELEMENTOS DEL DOM
  ================================================================
  document.querySelector permite buscar elementos usando selectores CSS.
  Ejemplo: "#themeToggle" busca un elemento con id="themeToggle".
*/
const menuToggle = document.querySelector(".menu-toggle");
/* Selecciona el boton del menu hamburguesa. Se usa para abrir o cerrar la navegacion en pantallas pequenas. */
const navMenu = document.querySelector("#navMenu");
/* Selecciona el contenedor del menu de navegacion. A este elemento se le agrega o quita la clase is-open. */
const navLinks = document.querySelectorAll(".nav-menu a");
/* Selecciona todos los enlaces del menu. querySelectorAll devuelve una lista, por eso despues se recorre con forEach. */

const themeToggle = document.querySelector("#themeToggle");
/* Selecciona el boton encargado de cambiar entre tema claro y tema oscuro. */
const printButton = document.querySelector("#printButton");
/* Selecciona el boton que abre la ventana de impresion del navegador. */

const copyEmailButton = document.querySelector("#copyEmailButton");
/* Selecciona el boton que copia el correo al portapapeles. */
const emailText = document.querySelector("#emailText");
/* Selecciona el elemento que contiene el correo que se copiara. */

const contactForm = document.querySelector("#contactForm");
/* Selecciona el formulario de contacto para controlar su envio con JavaScript. */
const formFeedback = document.querySelector("#formFeedback");
/* Selecciona el espacio donde se mostraran mensajes de error o confirmacion del formulario. */

const currentYear = document.querySelector("#currentYear");
/* Selecciona el espacio del footer donde se escribira el ano actual. */
const revealElements = document.querySelectorAll(".reveal");
/* Selecciona todos los elementos que tendran animacion cuando aparezcan en pantalla. */
const sections = document.querySelectorAll("main section[id]");
/* Selecciona las secciones principales que tienen id. Se usan para saber que enlace del menu debe quedar activo. */

/*
  ================================================================
  2. MENÚ RESPONSIVE
  ================================================================
  En celulares el menú se oculta. Al presionar el botón, se agrega
  o se quita la clase .is-open para mostrarlo u ocultarlo.
*/
menuToggle.addEventListener("click", () => {
  /*
    addEventListener registra una funcion para un evento.
    Aqui la funcion flecha se ejecuta cada vez que el usuario hace clic
    en el boton del menu.
  */
  const isOpen = navMenu.classList.toggle("is-open");
  /*
    classList.toggle agrega la clase is-open si no existe, o la quita si ya existe.
    Devuelve true si el menu quedo abierto y false si quedo cerrado.
  */

  /*
    aria-expanded mejora la accesibilidad.
    true significa que el menú está abierto.
    false significa que está cerrado.
  */
  menuToggle.setAttribute("aria-expanded", String(isOpen));
  /*
    setAttribute cambia un atributo HTML desde JavaScript.
    String(isOpen) convierte true/false en texto, porque los atributos HTML
    se guardan como cadenas.
  */

  /* Cambia el texto alternativo del botón según el estado del menú. */
  menuToggle.setAttribute(
    "aria-label",
    isOpen ? "Cerrar menú de navegación" : "Abrir menú de navegación"
  );
  /*
    El operador ternario condicion ? valorSiTrue : valorSiFalse elige el texto
    segun el estado del menu. Esto ayuda a lectores de pantalla.
  */
});

/*
  Al hacer clic en un enlace del menú, cerramos el menú móvil.
  Esto mejora la experiencia en pantallas pequeñas.
*/
navLinks.forEach(link => {
  /*
    forEach recorre cada enlace guardado en navLinks.
    En cada vuelta, link representa un enlace individual.
  */
  link.addEventListener("click", () => {
    /* Cuando se toca un enlace, se cierra el menu movil. */
    navMenu.classList.remove("is-open");
    /* remove quita la clase is-open aunque no estuviera aplicada. */
    menuToggle.setAttribute("aria-expanded", "false");
    /* Actualiza la accesibilidad indicando que el menu ya esta cerrado. */
    menuToggle.setAttribute("aria-label", "Abrir menú de navegación");
    /* Restaura la descripcion del boton para la siguiente accion. */
  });
});

/*
  ================================================================
  3. TEMA CLARO / OSCURO
  ================================================================
  Guardamos la preferencia en localStorage para que el navegador recuerde
  el tema elegido aunque el usuario cierre la página.
*/
const savedTheme = localStorage.getItem("cv-theme");
/*
  localStorage.getItem lee un dato guardado en el navegador.
  Aqui busca la preferencia del tema con la clave cv-theme.
*/

if (savedTheme === "dark") {
  /* Si el usuario ya habia elegido modo oscuro, se restaura al cargar la pagina. */
  document.body.classList.add("dark-theme");
  /* Agrega la clase dark-theme al body para que CSS aplique colores oscuros. */
  themeToggle.textContent = "☀";
  /* Cambia el contenido visible del boton para indicar la accion disponible. */
}

themeToggle.addEventListener("click", () => {
  /* Este evento se activa al presionar el boton de tema. */
  const isDark = document.body.classList.toggle("dark-theme");
  /*
    Alterna la clase dark-theme en el body.
    Si queda activa, isDark es true; si se quita, isDark es false.
  */

  /* Cambiamos el ícono del botón según el tema activo. */
  themeToggle.textContent = isDark ? "☀" : "☾";
  /* textContent cambia el texto o icono visible dentro del boton. */

  /* Guardamos la preferencia en el navegador. */
  localStorage.setItem("cv-theme", isDark ? "dark" : "light");
  /*
    localStorage.setItem guarda la preferencia para proximas visitas.
    El valor guardado sera dark o light segun el tema activo.
  */
});

/*
  ================================================================
  4. BOTÓN GUARDAR PDF / IMPRIMIR
  ================================================================
  window.print() abre el cuadro de impresión del navegador.
  Desde allí el usuario puede elegir "Guardar como PDF".
*/
printButton.addEventListener("click", () => {
  /* Al hacer clic en el boton, se ejecuta la funcion nativa de impresion. */
  window.print();
  /*
    window.print abre el cuadro de impresion.
    Desde alli el usuario puede imprimir o guardar como PDF.
  */
});

/*
  ================================================================
  5. COPIAR CORREO AL PORTAPAPELES
  ================================================================
  navigator.clipboard.writeText copia texto al portapapeles.
  Es útil para que un reclutador copie rápido el correo del aprendiz.
*/
copyEmailButton.addEventListener("click", async () => {
  /*
    async permite usar await dentro de la funcion.
    Se usa porque copiar al portapapeles es una operacion asincrona.
  */
  try {
    /* try contiene el codigo que podria fallar. */
    await navigator.clipboard.writeText(emailText.textContent);
    /*
      navigator.clipboard.writeText copia texto al portapapeles.
      emailText.textContent obtiene el correo escrito en el HTML.
      await espera a que la copia termine antes de continuar.
    */
    copyEmailButton.textContent = "Correo copiado ✓";
    /* Muestra una confirmacion visual en el mismo boton. */

    /* Después de 2 segundos, regresamos el texto original del botón. */
    setTimeout(() => {
      /*
        setTimeout ejecuta esta funcion despues de un tiempo.
        2000 milisegundos equivalen a 2 segundos.
      */
      copyEmailButton.textContent = "Copiar correo";
    }, 2000);
  } catch (error) {
    /*
      catch se ejecuta si ocurre un error en el try.
      Por ejemplo, si el navegador bloquea el acceso al portapapeles.
    */
    copyEmailButton.textContent = "No se pudo copiar";

    setTimeout(() => {
      /* Despues de mostrar el error, el boton vuelve a su texto original. */
      copyEmailButton.textContent = "Copiar correo";
    }, 2000);
  }
});

/*
  ================================================================
  6. FORMULARIO DE CONTACTO DEMOSTRATIVO
  ================================================================
  Esta plantilla no tiene backend, por eso el formulario no envía correos reales.
  Aquí se muestra una validación básica y un mensaje de simulación.
*/
contactForm.addEventListener("submit", event => {
  /*
    El evento submit ocurre cuando el usuario intenta enviar el formulario.
    event contiene informacion del envio y permite controlar su comportamiento.
  */
  /* Evita que la página se recargue al enviar el formulario. */
  event.preventDefault();
  /*
    preventDefault cancela el comportamiento normal del formulario.
    Sin esto, la pagina se recargaria al enviar.
  */

  /* FormData permite leer los campos del formulario fácilmente. */
  const formData = new FormData(contactForm);
  /*
    FormData lee los campos del formulario usando sus atributos name.
    Por eso los campos deben llamarse name, email y message en el HTML.
  */
  const name = formData.get("name").trim();
  /* Lee el campo name y trim elimina espacios al inicio y al final. */
  const email = formData.get("email").trim();
  /* Lee el campo email y evita aceptar espacios como correo valido. */
  const message = formData.get("message").trim();
  /* Lee el campo message y elimina espacios sobrantes. */

  /* Validación simple para evitar campos vacíos. */
  if (!name || !email || !message) {
    /*
      El operador ! niega el valor.
      Si alguno de los campos esta vacio, la condicion se cumple.
    */
    formFeedback.textContent = "Por favor completa todos los campos.";
    /* Muestra el mensaje de error en pantalla. */
    return;
    /* Detiene la funcion para que no se ejecute el mensaje de exito. */
  }

  /* Mensaje de confirmación. En un proyecto real se conectaría con un backend. */
  formFeedback.textContent = "Mensaje validado. En un proyecto real aquí se enviaría al servidor.";
  /*
    Como esta plantilla no tiene backend, solo se confirma la validacion.
    En un proyecto real aqui se podria enviar la informacion con fetch.
  */

  /* Limpia el formulario después de validar. */
  contactForm.reset();
  /* Limpia todos los campos del formulario. */
});

/*
  ================================================================
  7. AÑO ACTUAL AUTOMÁTICO
  ================================================================
  Evita cambiar manualmente el año del footer cada nuevo año.
*/
currentYear.textContent = new Date().getFullYear();
/*
  new Date crea una fecha con el momento actual.
  getFullYear obtiene solo el ano.
  textContent coloca ese ano dentro del elemento del footer.
*/

/*
  ================================================================
  8. ANIMACIONES AL HACER SCROLL
  ================================================================
  IntersectionObserver detecta cuando un elemento entra en la pantalla.
  Cuando aparece, agregamos la clase .is-visible.
*/
const revealObserver = new IntersectionObserver(
  /*
    IntersectionObserver detecta cuando elementos entran o salen del area visible.
    Recibe una funcion callback y un objeto de opciones.
  */
  entries => {
    /* entries es una lista con los cambios de visibilidad detectados. */
    entries.forEach(entry => {
      /* Cada entry representa un elemento observado. */
      if (entry.isIntersecting) {
        /* isIntersecting es true cuando el elemento ya esta visible en pantalla. */
        entry.target.classList.add("is-visible");
        /*
          entry.target es el elemento HTML observado.
          Al agregar is-visible, CSS puede activar la animacion.
        */

        /*
          Dejamos de observar el elemento después de animarlo una vez.
          Esto mejora el rendimiento.
        */
        revealObserver.unobserve(entry.target);
        /*
          unobserve deja de observar ese elemento.
          Se usa porque la animacion solo necesita ejecutarse una vez.
        */
      }
    });
  },
  {
    threshold: 0.15
    /*
      threshold define cuanto debe verse el elemento antes de activar el observer.
      0.15 significa que basta con el 15% visible.
    */
  }
);

revealElements.forEach(element => {
  /* Registra cada elemento .reveal para que el observer lo vigile. */
  revealObserver.observe(element);
});

/*
  ================================================================
  9. ENLACE ACTIVO SEGÚN LA SECCIÓN VISIBLE
  ================================================================
  Esta función marca en el menú la sección donde está ubicado el usuario.
*/
const sectionObserver = new IntersectionObserver(
  /*
    Este observer detecta que seccion del main esta visible.
    Con esa informacion se resalta el enlace correspondiente del menu.
  */
  entries => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        /* Si la seccion se ve lo suficiente, se considera la seccion actual. */
        const currentId = entry.target.getAttribute("id");
        /*
          getAttribute("id") obtiene el id de la seccion visible.
          Ejemplo: <section id="perfil"> produce currentId = "perfil".
        */

        navLinks.forEach(link => {
          /* Recorre todos los enlaces para activar solo el que coincide. */
          const linkTarget = link.getAttribute("href").replace("#", "");
          /*
            getAttribute("href") lee el destino del enlace, por ejemplo "#perfil".
            replace("#", "") quita el simbolo # para compararlo con el id.
          */

          if (linkTarget === currentId) {
            /* Si el enlace apunta a la seccion visible, se marca como activo. */
            link.classList.add("active");
          } else {
            /* Si no coincide, se asegura que el enlace no quede resaltado. */
            link.classList.remove("active");
          }
        });
      }
    });
  },
  {
    threshold: 0.45
    /*
      Aqui el observer espera a que el 45% de la seccion sea visible.
      Esto hace que el enlace activo cambie en un momento mas natural.
    */
  }
);

sections.forEach(section => {
  /* Registra cada seccion principal para observarla durante el scroll. */
  sectionObserver.observe(section);
});
