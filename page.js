import { useState } from 'react';

export default function Home() {
  const [prompt, setPrompt] = useState('One-story 5,100 sq ft retail building');
  const [svg, setSvg] = useState(null);
  const [status, setStatus] = useState('idle');

  async function generate() {
    setStatus('requesting');
    try {
      const res = await fetch('/api/generate', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ prompt })
      });
      const json = await res.json();
      if (json.svg) setSvg(json.svg);
      setStatus('done');
    } catch (e) {
      setStatus('error');
    }
  }

  return (
    <div style={{ padding: 24, fontFamily: 'Inter, sans-serif' }}>
      <h1>SiteFit (Web Preview)</h1>
      <p>Type a prompt and click Generate — this calls the Flask backend.</p>
      <div style={{ marginTop: 12 }}>
        <input value={prompt} onChange={e=>setPrompt(e.target.value)} style={{ width: '60%', padding:8 }} />
        <button onClick={generate} style={{ marginLeft: 8, padding:'8px 12px' }}>Generate</button>
      </div>
      <div style={{ marginTop: 18 }}>
        <strong>Status:</strong> {status}
      </div>
      <div style={{ marginTop: 18, border:'1px solid #eee', padding:12, minHeight:200 }}>
        {svg ? <div dangerouslySetInnerHTML={{ __html: svg }} /> : <div style={{ color:'#777' }}>No plan yet — generate to see SVG output.</div>}
      </div>
    </div>
  );
}
