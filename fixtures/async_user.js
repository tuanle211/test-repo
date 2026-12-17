async function loadUser(id) {
  return { id, email: 'example@example.invalid' };
}

async function getEmail(id) {
  const user = loadUser(id);
  return user.email.toLowerCase();
}

function displayName(user) {
  if (user === null) return 'Unknown';
  return user.name;
}
