async function toggleRead(ev, bookId) {
  ev.preventDefault();
  const resp = await fetch(`/book/${bookId}/toggle_read`, { method: 'POST' });
  const data = await resp.json();
  if (data.ok) {
    alert('Status changed to: ' + data.status);
    location.reload();
  } else {
    alert('Error toggling read status.');
  }
}
