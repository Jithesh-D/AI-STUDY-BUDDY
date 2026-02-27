require("dotenv").config();

const API_KEY = process.env.GEMINI_API_KEY;

if (!API_KEY) {
  console.error("❌ ERROR: GEMINI_API_KEY not found in environment variables!");
  console.error("Set it with: $env:GEMINI_API_KEY='your-api-key' (PowerShell)");
  process.exit(1);
}

console.log("✅ API Key found!");
console.log(`Key starts with: ${API_KEY.substring(0, 10)}...`);

async function testGeminiAPI() {
  try {
    console.log("\n🔄 Testing Gemini API...");

    const url =
      "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent";

    const requestBody = {
      contents: [
        {
          parts: [
            {
              text: "Say hello in one sentence",
            },
          ],
        },
      ],
    };

    const response = await fetch(`${url}?key=${API_KEY}`, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify(requestBody),
    });

    const data = await response.json();

    if (response.ok) {
      console.log("✅ API is WORKING!");
      console.log("\n📝 Response:");
      console.log(data.candidates[0].content.parts[0].text);
    } else {
      console.error("❌ API Error:");
      console.error(data);
    }
  } catch (error) {
    console.error("❌ Request failed:", error.message);
  }
}

testGeminiAPI();
