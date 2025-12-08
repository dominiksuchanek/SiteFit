export default async function handler(req, res) {
  const backend = process.env.BACKEND_URL || 'http://localhost:5000';
  try {
    const r = await fetch(`${backend}/generate`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(req.body)
    });
    const json = await r.json();
    res.status(200).json(json);
  } catch (e) {
    res.status(500).json({ error: e.message });
  }
}
