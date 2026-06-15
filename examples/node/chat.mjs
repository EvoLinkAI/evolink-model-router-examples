const apiKey = process.env.EVOLINK_API_KEY;
const model = process.env.EVOLINK_MODEL || "gpt-5.4";

if (!apiKey) {
  throw new Error("Set EVOLINK_API_KEY before running this example.");
}

const response = await fetch("https://direct.evolink.ai/v1/chat/completions", {
  method: "POST",
  headers: {
    Authorization: `Bearer ${apiKey}`,
    "Content-Type": "application/json",
  },
  body: JSON.stringify({
    model,
    messages: [
      {
        role: "user",
        content: "Write a concise checklist for migrating an OpenAI app to EvoLink.",
      },
    ],
  }),
});

if (!response.ok) {
  throw new Error(`${response.status} ${await response.text()}`);
}

console.log(JSON.stringify(await response.json(), null, 2));
