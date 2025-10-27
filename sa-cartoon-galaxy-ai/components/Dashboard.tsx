"use client";

export default function Dashboard() {
  const stats = [
    { label: "Total Videos", value: "127", icon: "🎥", color: "from-blue-500 to-cyan-500" },
    { label: "Subscribers", value: "45.2K", icon: "👥", color: "from-purple-500 to-pink-500" },
    { label: "Total Views", value: "2.1M", icon: "👁️", color: "from-green-500 to-emerald-500" },
    { label: "Avg. Watch Time", value: "8:42", icon: "⏱️", color: "from-orange-500 to-red-500" },
  ];

  const recentIdeas = [
    { title: "Space Adventure with Cartoon Aliens", category: "Adventure", status: "New" },
    { title: "Funny 3D Cartoon Compilation", category: "Comedy", status: "Trending" },
    { title: "Superhero Training Academy", category: "Action", status: "Popular" },
    { title: "Underwater Cartoon World Tour", category: "Educational", status: "New" },
  ];

  const trendingTopics = [
    { topic: "3D Animation Tutorials", engagement: "High", trend: "↑ 23%" },
    { topic: "Cartoon Character Design", engagement: "Medium", trend: "↑ 15%" },
    { topic: "Funny Cartoon Shorts", engagement: "High", trend: "↑ 31%" },
    { topic: "3D Modeling Tips", engagement: "Medium", trend: "↑ 12%" },
  ];

  return (
    <div className="space-y-6">
      {/* Welcome Section */}
      <div className="bg-gradient-to-r from-purple-600/30 to-pink-600/30 backdrop-blur-sm border border-white/20 rounded-2xl p-8">
        <h2 className="text-3xl font-bold text-white mb-2">Welcome back, Sarfaraz! 👋</h2>
        <p className="text-purple-200 text-lg">
          Your AI assistant is ready to help you create amazing 3D cartoon content for SA Cartoon Galaxy
        </p>
      </div>

      {/* Stats Grid */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
        {stats.map((stat, index) => (
          <div
            key={index}
            className="bg-white/10 backdrop-blur-sm border border-white/20 rounded-xl p-6 hover:bg-white/15 transition-all"
          >
            <div className={`w-12 h-12 bg-gradient-to-br ${stat.color} rounded-lg flex items-center justify-center mb-4`}>
              <span className="text-2xl">{stat.icon}</span>
            </div>
            <p className="text-purple-200 text-sm mb-1">{stat.label}</p>
            <p className="text-white text-3xl font-bold">{stat.value}</p>
          </div>
        ))}
      </div>

      {/* Two Column Layout */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        {/* Recent Content Ideas */}
        <div className="bg-white/10 backdrop-blur-sm border border-white/20 rounded-xl p-6">
          <h3 className="text-xl font-bold text-white mb-4 flex items-center">
            <span className="mr-2">💡</span>
            AI Generated Ideas
          </h3>
          <div className="space-y-3">
            {recentIdeas.map((idea, index) => (
              <div
                key={index}
                className="bg-black/30 border border-white/10 rounded-lg p-4 hover:bg-black/40 transition-all"
              >
                <div className="flex items-start justify-between">
                  <div className="flex-1">
                    <h4 className="text-white font-medium mb-1">{idea.title}</h4>
                    <p className="text-purple-300 text-sm">{idea.category}</p>
                  </div>
                  <span className={`px-3 py-1 rounded-full text-xs font-medium ${
                    idea.status === "Trending" ? "bg-orange-500/20 text-orange-300" :
                    idea.status === "Popular" ? "bg-green-500/20 text-green-300" :
                    "bg-blue-500/20 text-blue-300"
                  }`}>
                    {idea.status}
                  </span>
                </div>
              </div>
            ))}
          </div>
        </div>

        {/* Trending Topics */}
        <div className="bg-white/10 backdrop-blur-sm border border-white/20 rounded-xl p-6">
          <h3 className="text-xl font-bold text-white mb-4 flex items-center">
            <span className="mr-2">🔥</span>
            Trending in 3D Cartoons
          </h3>
          <div className="space-y-3">
            {trendingTopics.map((item, index) => (
              <div
                key={index}
                className="bg-black/30 border border-white/10 rounded-lg p-4 hover:bg-black/40 transition-all"
              >
                <div className="flex items-center justify-between mb-2">
                  <h4 className="text-white font-medium">{item.topic}</h4>
                  <span className="text-green-400 font-medium text-sm">{item.trend}</span>
                </div>
                <div className="flex items-center space-x-2">
                  <span className={`px-2 py-1 rounded text-xs ${
                    item.engagement === "High" ? "bg-red-500/20 text-red-300" : "bg-yellow-500/20 text-yellow-300"
                  }`}>
                    {item.engagement} Engagement
                  </span>
                </div>
              </div>
            ))}
          </div>
        </div>
      </div>

      {/* Quick Actions */}
      <div className="bg-white/10 backdrop-blur-sm border border-white/20 rounded-xl p-6">
        <h3 className="text-xl font-bold text-white mb-4">Quick Actions</h3>
        <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
          <button className="bg-gradient-to-r from-purple-600 to-pink-600 hover:from-purple-700 hover:to-pink-700 text-white font-medium py-4 px-6 rounded-xl transition-all">
            <span className="text-2xl mb-2 block">✨</span>
            Generate Video Ideas
          </button>
          <button className="bg-gradient-to-r from-blue-600 to-cyan-600 hover:from-blue-700 hover:to-cyan-700 text-white font-medium py-4 px-6 rounded-xl transition-all">
            <span className="text-2xl mb-2 block">📝</span>
            Write Script
          </button>
          <button className="bg-gradient-to-r from-green-600 to-emerald-600 hover:from-green-700 hover:to-emerald-700 text-white font-medium py-4 px-6 rounded-xl transition-all">
            <span className="text-2xl mb-2 block">🎨</span>
            Design Character
          </button>
        </div>
      </div>
    </div>
  );
}
