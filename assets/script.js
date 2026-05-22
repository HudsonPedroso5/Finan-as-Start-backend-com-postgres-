// FINANÇAS START — JS estático compartilhado
function navigate(page) { window.location.href = page; }

function logout() {
  localStorage.removeItem('fs_user');
  window.location.href = 'login.html';
}

function requireAuth() {
  if (!localStorage.getItem('fs_user')) {
    window.location.href = 'login.html';
  }
}

function handleLogin(e) {
  e.preventDefault();
  const email = document.getElementById('email').value;
  const senha = document.getElementById('password').value;

  // Envia requisição para a API /login
  fetch('/login', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ email: email, senha: senha })
  })
    .then(async res => {
      if (res.ok) {
        // usa o nome do email como fallback
        const name = email.split('@')[0] || 'Você';
        localStorage.setItem('fs_user', JSON.stringify({ name: name.charAt(0).toUpperCase() + name.slice(1), email }));
        // Redireciona para a página de perfil após login
        window.location.href = 'profile.html';
      } else {
        const err = await res.json().catch(() => ({}));
        alert(err.erro || 'Falha no login');
      }
    })
    .catch(() => alert('Erro de rede ao conectar com a API'));
  return false;
}

function handleSignup(e) {
  e.preventDefault();
  const name = document.getElementById('name').value;
  const email = document.getElementById('email').value;
  const senha = document.getElementById('password').value;

  // Envia requisição para a API /cadastro
  fetch('/cadastro', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ nome: name, email: email, senha: senha })
  })
    .then(async res => {
      if (res.status === 201) {
        localStorage.setItem('fs_user', JSON.stringify({ name, email }));
        // Redireciona para a página de perfil após cadastro
        window.location.href = 'profile.html';
      } else {
        const err = await res.json().catch(() => ({}));
        alert(err.erro || 'Falha no cadastro');
      }
    })
    .catch(() => alert('Erro de rede ao conectar com a API'));
  return false;
}

function setUserGreeting() {
  const user = JSON.parse(localStorage.getItem('fs_user') || '{}');
  const el = document.getElementById('userName');
  if (el) el.textContent = user.name || 'Você';
  const av = document.getElementById('userInitial');
  if (av) av.textContent = (user.name || 'V').charAt(0).toUpperCase();
  const em = document.getElementById('userEmail');
  if (em) em.textContent = user.email || '';
}
