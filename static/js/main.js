// ===== Header shadow on scroll =====
const header = document.getElementById('header');
window.addEventListener('scroll', () => {
  header.classList.toggle('scrolled', window.scrollY > 10);
});

// ===== Mobile menu =====
const burger = document.getElementById('burger');
const nav = document.getElementById('nav');
if (burger && nav) {
  burger.addEventListener('click', () => {
    burger.classList.toggle('active');
    nav.classList.toggle('open');
  });
  nav.querySelectorAll('.nav__link').forEach((link) => {
    link.addEventListener('click', () => {
      burger.classList.remove('active');
      nav.classList.remove('open');
    });
  });
}

// ===== Reveal on scroll =====
const reveals = document.querySelectorAll('.reveal');
const io = new IntersectionObserver(
  (entries) => {
    entries.forEach((entry, i) => {
      if (entry.isIntersecting) {
        setTimeout(() => entry.target.classList.add('show'), i * 80);
        io.unobserve(entry.target);
      }
    });
  },
  { threshold: 0.12 }
);
reveals.forEach((el) => io.observe(el));

// ===== Ajax forms =====
function handleAjaxForm(formId, statusId) {
  const form = document.getElementById(formId);
  if (form) {
    form.addEventListener('submit', (e) => {
      e.preventDefault();
      const status = document.getElementById(statusId);
      const formData = new FormData(form);
      const url = form.getAttribute('action') || window.location.pathname;
      
      if (status) {
        status.style.color = 'var(--blue, #3b82f6)';
        status.textContent = 'Отправка...';
      }
      
      fetch(url, {
        method: 'POST',
        body: formData,
        headers: {
          'X-Requested-With': 'XMLHttpRequest'
        }
      })
      .then(response => {
        if (!response.ok) {
          throw new Error('Ошибка сервера');
        }
        return response.json();
      })
      .then(data => {
        if (status) {
          if (data.status === 'success') {
            status.style.color = '#16a34a';
            status.textContent = data.message;
            form.reset();
          } else {
            status.style.color = '#dc2626';
            status.textContent = data.message || 'Ошибка отправки.';
          }
          setTimeout(() => (status.textContent = ''), 5000);
        }
      })
      .catch(error => {
        if (status) {
          status.style.color = '#dc2626';
          status.textContent = 'Не удалось отправить. Пожалуйста, попробуйте позже.';
          setTimeout(() => (status.textContent = ''), 5000);
        }
      });
    });
  }
}

handleAjaxForm('contactForm', 'formStatus');
handleAjaxForm('searchForm', 'searchStatus');
handleAjaxForm('subscribeForm', 'subscribeStatus');

