document.getElementById('loginForm').addEventListener('submit', async (e) => {
  e.preventDefault();

  const user = document.getElementById('username').value.trim();
  const pass = document.getElementById('password').value.trim();

  if (!user || !pass) {
    showPopup('Please enter both username and password');
    return;
  }

  try {
    const res = await fetch('/login', {
      method: 'POST',
      headers: {'Content-Type': 'application/json'},
      body: JSON.stringify({username: user, password: pass})
    });

    if (res.ok) {
      window.location.href = '/chat';
    } else {
      const msg = await res.text();
      showPopup(msg || 'Login failed');
    }
  } catch (err) {
    showPopup('Network error');
  }
});

function showPopup(message) {
  const popup = document.getElementById('popup');
  popup.textContent = message;
  popup.classList.remove('hidden');
  setTimeout(() => {
    popup.classList.add('hidden');
  }, 3000);
}
