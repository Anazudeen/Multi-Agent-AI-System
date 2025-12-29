const BASE_URL = 'http://127.0.0.1:8000';

export async function runTask(query) {
  try {
    const response = await fetch(`${BASE_URL}/api/v1/run-task`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ query }),
    });

    if (!response.ok) throw new Error('Backend error');

    return await response.json(); // must await
  } catch (err) {
    console.error("API ERROR:", err);
    throw err;
  }
}
