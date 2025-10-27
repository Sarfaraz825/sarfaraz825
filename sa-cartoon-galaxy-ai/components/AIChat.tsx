"use client";

import { useState } from "react";

interface Message {
  role: "user" | "assistant";
  content: string;
}

export default function AIChat() {
  const [messages, setMessages] = useState<Message[]>([
    {
      role: "assistant",
      content: "Hello! I'm your AI assistant for SA Cartoon Galaxy. I can help you with:\n\n• Generating video ideas for 3D cartoons\n• Writing scripts and storylines\n• Creating character concepts\n• Optimizing titles and descriptions for SEO\n• Analyzing trending topics\n• Suggesting thumbnail text\n\nHow can I help you today?",
    },
  ]);
  const [input, setInput] = useState("");
  const [isTyping, setIsTyping] = useState(false);

  const quickPrompts = [
    "Generate 5 video ideas for kids",
    "Write a script for a 3-minute cartoon",
    "Suggest trending topics in 3D animation",
    "Create a character backstory",
    "Optimize my video title for SEO",
  ];

  const handleSend = () => {
    if (!input.trim()) return;

    const userMessage: Message = { role: "user", content: input };
    setMessages([...messages, userMessage]);
    setInput("");
    setIsTyping(true);

    // Simulate AI response
    setTimeout(() => {
      const aiResponse = generateAIResponse(input);
      setMessages((prev) => [...prev, { role: "assistant", content: aiResponse }]);
      setIsTyping(false);
    }, 1500);
  };

  const generateAIResponse = (userInput: string): string => {
    const lowerInput = userInput.toLowerCase();

    if (lowerInput.includes("video idea") || lowerInput.includes("content idea")) {
      return `Here are 5 engaging 3D cartoon video ideas for SA Cartoon Galaxy:

1. **"Space Explorers: The Lost Planet"** - A group of cartoon astronauts discover a mysterious planet with funny alien creatures
2. **"Superhero Training Day"** - Young superheroes learn their powers in a hilarious training academy
3. **"Underwater Adventure: The Coral Kingdom"** - Colorful sea creatures embark on a quest to save their reef
4. **"Robot Friends Forever"** - A heartwarming story about a lonely robot finding friendship
5. **"Time Travel Trouble"** - Kids accidentally travel through time and meet historical cartoon characters

Each of these can be 5-10 minutes long and perfect for your 3D animation style!`;
    }

    if (lowerInput.includes("script")) {
      return `Here's a script outline for a 3-minute 3D cartoon:

**Title: "The Magic Paintbrush"**

**Scene 1 (0:00-0:30):**
- Young artist character discovers a glowing paintbrush in an old art shop
- Mysterious shopkeeper warns: "This brush brings drawings to life!"

**Scene 2 (0:30-1:30):**
- Artist draws a cute cartoon dog - it jumps off the paper!
- Dog causes funny chaos around the house
- Artist tries to draw a cage, but dog is too quick

**Scene 3 (1:30-2:30):**
- Artist realizes dog is lonely, draws a friend
- Two cartoon pets become best friends
- Heartwarming moment of connection

**Scene 4 (2:30-3:00):**
- Artist learns responsibility and creativity
- End with a smile and "What will you create today?"

Perfect for your 3D animation style with lots of visual gags!`;
    }

    if (lowerInput.includes("character")) {
      return `Here's a character concept for your 3D cartoon:

**Character Name:** Zippy the Space Explorer

**Appearance:**
- Bright blue alien with big expressive eyes
- Wears a shiny orange space suit
- Has three antennae that light up with emotions
- Small and round body (cute and huggable design)

**Personality:**
- Curious and adventurous
- Sometimes clumsy but always optimistic
- Loves making new friends
- Gets excited about discovering new things

**Catchphrase:** "Let's zoom to the stars!"

**Backstory:** Zippy comes from Planet Zephyr and travels the galaxy in a tiny rocket ship, learning about different worlds and making friends everywhere.

This character would be perfect for recurring episodes and merchandise!`;
    }

    if (lowerInput.includes("seo") || lowerInput.includes("title") || lowerInput.includes("optimize")) {
      return `Here are SEO-optimized title suggestions for your 3D cartoon videos:

**For Kids Content:**
- "Funny 3D Cartoon for Kids | Space Adventure | SA Cartoon Galaxy"
- "Best 3D Animation for Children | Educational & Fun | [Character Name]"
- "Kids Cartoon 2025 | 3D Animated Stories | Family Friendly"

**SEO Tips:**
1. Include main keyword at the beginning
2. Add year (2025) for freshness
3. Use pipe separators (|) for multiple keywords
4. Keep under 60 characters when possible
5. Include your channel name for branding

**Description Template:**
"Welcome to SA Cartoon Galaxy! 🎬 Watch this amazing 3D cartoon adventure featuring [character]. Perfect for kids and families!

🌟 Subscribe for more 3D cartoons
⏰ New videos every [day]
👍 Like if you enjoyed!

#3DCartoon #KidsAnimation #CartoonGalaxy"

This will help your videos rank better in YouTube search!`;
    }

    if (lowerInput.includes("trending") || lowerInput.includes("topic")) {
      return `Here are the trending topics in 3D cartoon content right now:

**Hot Topics:**
1. **Space & Sci-Fi Themes** - Aliens, rockets, planets (↑ 35% engagement)
2. **Superhero Training** - Kids with powers learning to be heroes (↑ 28%)
3. **Funny Animal Characters** - Talking pets and wildlife (↑ 42%)
4. **Educational Adventures** - Learning through fun stories (↑ 31%)
5. **Friendship Stories** - Heartwarming tales about making friends (↑ 25%)

**Trending Formats:**
- Short-form content (3-5 minutes)
- Series with recurring characters
- Interactive elements (asking viewers questions)
- Behind-the-scenes of 3D animation

**Best Upload Times:**
- Weekends: 9 AM - 12 PM
- Weekdays: 3 PM - 6 PM (after school)

Focus on these topics to maximize your reach!`;
    }

    return `I understand you're asking about "${userInput}". 

As your AI assistant for SA Cartoon Galaxy, I can help you with:

• **Content Creation**: Video ideas, scripts, storylines
• **Character Development**: Design, backstories, personalities
• **SEO Optimization**: Titles, descriptions, tags
• **Trend Analysis**: What's popular in 3D cartoons
• **Channel Growth**: Strategies to increase subscribers

Could you be more specific about what you'd like help with? For example:
- "Generate video ideas about [topic]"
- "Write a script for [type of cartoon]"
- "Create a character that is [description]"
- "Optimize my title about [topic]"`;
  };

  const handleQuickPrompt = (prompt: string) => {
    setInput(prompt);
  };

  return (
    <div className="max-w-5xl mx-auto">
      <div className="bg-white/10 backdrop-blur-sm border border-white/20 rounded-2xl overflow-hidden">
        {/* Chat Header */}
        <div className="bg-gradient-to-r from-purple-600/50 to-pink-600/50 p-4 border-b border-white/20">
          <h2 className="text-xl font-bold text-white flex items-center">
            <span className="mr-2">🤖</span>
            AI Content Assistant
          </h2>
          <p className="text-purple-200 text-sm mt-1">Specialized in 3D cartoon content creation</p>
        </div>

        {/* Messages */}
        <div className="h-[500px] overflow-y-auto p-6 space-y-4">
          {messages.map((message, index) => (
            <div
              key={index}
              className={`flex ${message.role === "user" ? "justify-end" : "justify-start"}`}
            >
              <div
                className={`max-w-[80%] rounded-2xl p-4 ${
                  message.role === "user"
                    ? "bg-gradient-to-r from-purple-600 to-pink-600 text-white"
                    : "bg-black/40 border border-white/20 text-white"
                }`}
              >
                <div className="flex items-start space-x-2">
                  <span className="text-xl">
                    {message.role === "user" ? "👤" : "🤖"}
                  </span>
                  <div className="flex-1">
                    <p className="whitespace-pre-wrap">{message.content}</p>
                  </div>
                </div>
              </div>
            </div>
          ))}
          {isTyping && (
            <div className="flex justify-start">
              <div className="bg-black/40 border border-white/20 rounded-2xl p-4">
                <div className="flex items-center space-x-2">
                  <span className="text-xl">🤖</span>
                  <div className="flex space-x-1">
                    <div className="w-2 h-2 bg-purple-400 rounded-full animate-bounce"></div>
                    <div className="w-2 h-2 bg-purple-400 rounded-full animate-bounce" style={{ animationDelay: "0.1s" }}></div>
                    <div className="w-2 h-2 bg-purple-400 rounded-full animate-bounce" style={{ animationDelay: "0.2s" }}></div>
                  </div>
                </div>
              </div>
            </div>
          )}
        </div>

        {/* Quick Prompts */}
        <div className="px-6 py-3 border-t border-white/20 bg-black/20">
          <p className="text-purple-300 text-sm mb-2">Quick prompts:</p>
          <div className="flex flex-wrap gap-2">
            {quickPrompts.map((prompt, index) => (
              <button
                key={index}
                onClick={() => handleQuickPrompt(prompt)}
                className="px-3 py-1 bg-purple-600/30 hover:bg-purple-600/50 border border-purple-400/30 rounded-full text-sm text-purple-200 transition-all"
              >
                {prompt}
              </button>
            ))}
          </div>
        </div>

        {/* Input Area */}
        <div className="p-4 border-t border-white/20 bg-black/20">
          <div className="flex space-x-2">
            <input
              type="text"
              value={input}
              onChange={(e) => setInput(e.target.value)}
              onKeyPress={(e) => e.key === "Enter" && handleSend()}
              placeholder="Ask me anything about your 3D cartoon content..."
              className="flex-1 bg-white/10 border border-white/20 rounded-xl px-4 py-3 text-white placeholder-purple-300 focus:outline-none focus:ring-2 focus:ring-purple-500"
            />
            <button
              onClick={handleSend}
              disabled={!input.trim()}
              className="bg-gradient-to-r from-purple-600 to-pink-600 hover:from-purple-700 hover:to-pink-700 disabled:opacity-50 disabled:cursor-not-allowed text-white font-medium px-6 py-3 rounded-xl transition-all"
            >
              Send
            </button>
          </div>
        </div>
      </div>
    </div>
  );
}
