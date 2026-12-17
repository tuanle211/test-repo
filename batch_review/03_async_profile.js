async function loadProfile(id) {
  return { id, name: 'Sample' };
}

async function getUpperName(id) {
  const profile = loadProfile(id);
  return profile.name.toUpperCase();
}
