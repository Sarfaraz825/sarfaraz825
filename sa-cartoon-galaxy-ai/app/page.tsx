"use client";

import { useState } from "react";
import Dashboard from "@/components/Dashboard";
import AIChat from "@/components/AIChat";
import ContentTools from "@/components/ContentTools";
import CharacterDev from "@/components/CharacterDev";

export default function Home() {
  const [activeTab, setActiveTab] = useState("dashboard");

  return (
    <div className="min-h-screen bg-gradient-to-br from-purple-900 via-blue-900 to-indigo-900">
      {/* Header */}
      <header className="bg-black/30 backdrop-blur-md border-b border-white/10">
        <div className="container mx-auto px-4 py-4">
          <div className="flex items-center justify-between">
            <div className="flex items-center space-x-3">
              <div className="w-12 h-12 bg-gradient-to-br from-purple-500 to-pink-500 rounded-xl flex items-center justify-center">
                <span className="text-2xl">🎬</span>
              </div>
              <div>
                <h1 className="text-2xl font-bold text-white">SA Cartoon Galaxy</h1>
                <p className="text-sm text-purple-300">AI Content Assistant</p>
              </div>
            </div>
            <div className="flex items-center space-x-2">
              <div className="px-4 py-2 bg-green-500/20 border border-green-500/50 rounded-lg">
                <span className="text-green-400 text-sm font-medium">● AI Active</span>
              </div>
            </div>
          </div>
        </div>
      </header>

      {/* Navigation */}
      <nav className="bg-black/20 backdrop-blur-sm border-b border-white/10">
        <div className="container mx-auto px-4">
          <div className="flex space-x-1">
            {[
              { id: "dashboard", label: "Dashboard", icon: "📊" },
              { id: "chat", label: "AI Chat", icon: "💬" },
              { id: "tools", label: "Content Tools", icon: "🛠️" },
              { id: "characters", label: "Characters", icon: "🎭" },
            ].map((tab) => (
              <button
                key={tab.id}
                onClick={() => setActiveTab(tab.id)}
                className={`px-6 py-3 font-medium transition-all ${
                  activeTab === tab.id
                    ? "text-white bg-purple-600/50 border-b-2 border-purple-400"
                    : "text-purple-200 hover:text-white hover:bg-white/5"
                }`}
              >
                <span className="mr-2">{tab.icon}</span>
                {tab.label}
              </button>
            ))}
          </div>
        </div>
      </nav>

      {/* Main Content */}
      <main className="container mx-auto px-4 py-8">
        {activeTab === "dashboard" && <Dashboard />}
        {activeTab === "chat" && <AIChat />}
        {activeTab === "tools" && <ContentTools />}
        {activeTab === "characters" && <CharacterDev />}
      </main>

      {/* Footer */}
      <footer className="bg-black/30 backdrop-blur-md border-t border-white/10 mt-12">
        <div className="container mx-auto px-4 py-6 text-center text-purple-300">
          <p>© 2025 SA Cartoon Galaxy AI Agent | Powered by AI Technology</p>
        </div>
      </footer>
    </div>
  );
}
