const express = require("express");
const rateLimit = require("express-rate-limit");
const Anthropic = require("@anthropic-ai/sdk");

const app = express();
app.set("trust proxy", 1);
app.use(express.json({ limit: "50kb" }));
app.use(express.static("public"));

// API key is read from an environment variable, never sent to the browser
const client = new Anthropic({ apiKey: process.env.ANTHROPIC_API_KEY });

// Protect your bill: 20 messages per minute per visitor
app.use("/api/", rateLimit({ windowMs: 60_000, max: 20 }));

const SYSTEM = "You are a helpful, friendly AI assistant.";

app.post("/api/chat", async (req, res) => {
  try {
    const messages = (req.body.messages || [])
      .slice(-20)
      .filter(m => (m.role === "user" || m.role === "assistant") && typeof m.content === "string")
      .map(m => ({ role: m.role, content: m.content.slice(0, 4000) }));
    if (!messages.length || messages[messages.length - 1].role !== "user")
      return res.status(400).json({ error: "Bad request" });

    const r = await client.messages.create({
      model: "claude-sonnet-5-5",
      max_tokens: 1000,
      system: SYSTEM,
      messages,
    });
    res.json({ text: r.content.map(b => b.text || "").join("") });
  } catch (e) {
    console.error(e);
    res.status(500).json({ error: "Server error" });
  }
});

app.listen(process.env.PORT || 3000, () => console.log("Running"));
