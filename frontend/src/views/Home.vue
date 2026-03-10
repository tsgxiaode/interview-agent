<template>
  <div class="home">
    <div class="hero">
      <h1>InterviewAgent</h1>
      <p>AI模拟面试官，帮你轻松备战技术面试</p>
      <div class="actions">
        <button class="btn-primary" @click="$router.push('/setup')">开始模拟面试</button>
        <button class="btn-secondary" @click="$router.push('/history')">历史记录</button>
      </div>
    </div>
    <div class="features">
      <div class="feature">
        <span class="icon">📄</span>
        <h3>智能简历分析</h3>
        <p>上传简历，AI自动解析技能和项目经历</p>
      </div>
      <div class="feature">
        <span class="icon">🎯</span>
        <h3>定制面试题</h3>
        <p>根据岗位要求生成针对性面试题库</p>
      </div>
      <div class="feature">
        <span class="icon">💬</span>
        <h3>真实面试体验</h3>
        <p>多轮对话、追问，模拟真实面试场景</p>
      </div>
      <div class="feature">
        <span class="icon">📊</span>
        <h3>详细评估报告</h3>
        <p>面试结束生成评分报告和改进建议</p>
      </div>
    </div>
  </div>
</template>

<style scoped>
.home {
  max-width: 900px;
  margin: 0 auto;
  padding: 60px 24px;
}
.hero {
  text-align: center;
  margin-bottom: 60px;
}
.hero h1 {
  font-size: 3rem;
  font-weight: 700;
  color: #3B82F6;
  margin-bottom: 12px;
}
.hero p {
  font-size: 1.2rem;
  color: #9CA3AF;
  margin-bottom: 32px;
}
.actions {
  display: flex;
  gap: 16px;
  justify-content: center;
}
.features {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 24px;
}
.feature {
  background: #1F2937;
  border: 1px solid #374151;
  border-radius: 12px;
  padding: 24px;
  text-align: center;
}
.feature .icon { font-size: 2rem; }
.feature h3 { color: #F9FAFB; margin: 12px 0 8px; }
.feature p { color: #9CA3AF; font-size: 0.9rem; }
</style>
