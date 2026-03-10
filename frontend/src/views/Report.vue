<template>
  <div class="report" v-if="report">
    <div class="report-header">
      <h2>面试报告</h2>
      <p>{{ report.targetPosition }} · {{ report.date }} · {{ Math.floor(report.duration / 60) }}分钟</p>
      <div class="overall-score">
        <span class="score-num">{{ report.overallScore }}</span>
        <span class="score-label">综合评分</span>
      </div>
    </div>

    <div class="dimensions">
      <h3>维度评分</h3>
      <div class="dim-list">
        <div v-for="(val, key) in report.dimensionScores" :key="key" class="dim-item">
          <span class="dim-label">{{ dimLabels[key as keyof typeof dimLabels] }}</span>
          <div class="dim-bar"><div class="dim-fill" :style="{ width: val + '%' }"></div></div>
          <span class="dim-val">{{ val }}</span>
        </div>
      </div>
    </div>

    <div class="reviews">
      <h3>逐题点评</h3>
      <div v-for="review in report.questionReviews" :key="review.questionId" class="review-card">
        <div class="review-header" @click="toggleReview(review.questionId)">
          <span class="q-text">{{ review.question }}</span>
          <span class="q-score" :class="scoreClass(review.score)">{{ review.score }}/10</span>
        </div>
        <div v-if="expanded.has(review.questionId)" class="review-body">
          <div class="section"><label>你的回答</label><p>{{ review.userAnswer }}</p></div>
          <div class="section" v-if="review.strengths.length"><label>亮点</label>
            <ul><li v-for="s in review.strengths" :key="s">{{ s }}</li></ul></div>
          <div class="section" v-if="review.weaknesses.length"><label>不足</label>
            <ul><li v-for="w in review.weaknesses" :key="w">{{ w }}</li></ul></div>
          <div class="section"><label>参考答案</label><p>{{ review.referenceAnswer }}</p></div>
          <div class="section"><label>改进建议</label><p>{{ review.suggestion }}</p></div>
        </div>
      </div>
    </div>

    <div class="suggestions">
      <h3>总体建议</h3>
      <ul><li v-for="s in report.overallSuggestions" :key="s">{{ s }}</li></ul>
    </div>

    <div class="study-plan">
      <h3>学习计划</h3>
      <ul><li v-for="s in report.studyPlan" :key="s">{{ s }}</li></ul>
    </div>

    <div class="actions">
      <button class="btn-primary" @click="exportMarkdown">导出 Markdown</button>
      <button class="btn-secondary" @click="$router.push('/')">返回首页</button>
    </div>
  </div>
  <div v-else class="loading">加载报告中...</div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { useRoute } from 'vue-router'
import type { InterviewReport } from '../types'

const route = useRoute()
const report = ref<InterviewReport | null>(null)
const expanded = ref(new Set<string>())

const dimLabels = {
  technicalDepth: '技术深度',
  expressionClarity: '表达清晰度',
  projectUnderstanding: '项目理解',
  problemSolving: '解决问题',
  communication: '沟通能力',
}

function scoreClass(score: number) {
  if (score >= 8) return 'score-high'
  if (score >= 6) return 'score-mid'
  return 'score-low'
}

function toggleReview(id: string) {
  if (expanded.value.has(id)) expanded.value.delete(id)
  else expanded.value.add(id)
}

onMounted(async () => {
  const id = route.params.id
  const res = await fetch(`/api/report/${id}`)
  if (res.ok) report.value = await res.json()
})

function exportMarkdown() {
  if (!report.value) return
  let md = `# 面试报告 - ${report.value.targetPosition}\n\n`
  md += `**综合评分**: ${report.value.overallScore}/100\n\n`
  md += `## 逐题点评\n\n`
  for (const r of report.value.questionReviews) {
    md += `### ${r.question} (${r.score}/10)\n${r.suggestion}\n\n`
  }
  md += `## 总体建议\n${report.value.overallSuggestions.map(s => `- ${s}`).join('\n')}\n`
  const blob = new Blob([md], { type: 'text/markdown' })
  const a = document.createElement('a')
  a.href = URL.createObjectURL(blob)
  a.download = `interview-report-${report.value.interviewId}.md`
  a.click()
}
</script>

<style scoped>
.report { max-width: 800px; margin: 0 auto; padding: 40px 24px; }
.report-header { text-align: center; margin-bottom: 40px; }
.report-header h2 { color: #F9FAFB; font-size: 2rem; }
.report-header p { color: #9CA3AF; margin: 8px 0 20px; }
.overall-score { display: inline-flex; flex-direction: column; align-items: center; background: #1F2937; border: 2px solid #3B82F6; border-radius: 16px; padding: 20px 40px; }
.score-num { font-size: 3rem; font-weight: 700; color: #3B82F6; }
.score-label { color: #9CA3AF; font-size: 0.9rem; }
.dimensions, .reviews, .suggestions, .study-plan { background: #1F2937; border: 1px solid #374151; border-radius: 12px; padding: 24px; margin-bottom: 24px; }
h3 { color: #F9FAFB; margin-bottom: 16px; }
.dim-item { display: flex; align-items: center; gap: 12px; margin-bottom: 12px; }
.dim-label { width: 100px; color: #9CA3AF; font-size: 0.9rem; }
.dim-bar { flex: 1; background: #374151; border-radius: 4px; height: 8px; }
.dim-fill { height: 100%; background: #3B82F6; border-radius: 4px; transition: width 0.5s; }
.dim-val { width: 30px; color: #F9FAFB; text-align: right; }
.review-card { border: 1px solid #374151; border-radius: 8px; margin-bottom: 12px; overflow: hidden; }
.review-header { display: flex; justify-content: space-between; align-items: center; padding: 12px 16px; cursor: pointer; background: #111827; }
.q-text { color: #F9FAFB; flex: 1; }
.q-score { font-weight: 700; padding: 2px 8px; border-radius: 4px; }
.score-high { color: #10B981; }
.score-mid { color: #F59E0B; }
.score-low { color: #EF4444; }
.review-body { padding: 16px; display: flex; flex-direction: column; gap: 12px; }
.section label { display: block; color: #6B7280; font-size: 0.8rem; margin-bottom: 4px; text-transform: uppercase; }
.section p { color: #D1D5DB; }
.section ul { color: #D1D5DB; padding-left: 20px; }
.actions { display: flex; gap: 12px; margin-top: 24px; }
.loading { text-align: center; color: #9CA3AF; padding: 60px; }
</style>
