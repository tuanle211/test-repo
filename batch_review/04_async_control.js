async function loadName(id) {
  return { id, name: 'Sample' };
}

async function getUpperName(id) {
  const profile = await loadName(id);
  return profile.name.toUpperCase();
}
