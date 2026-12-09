/* =====================================================================
 * File    : Week07-08-QuizGame/tests/quiz-data.test.js
 * Created : 2026-12-07 (KST, UTC+09:00)
 * Purpose : quiz-data.js 형식·분포 자동 검사 (CLAUDE.md 데이터 규칙과
 *           「교차 검증 가이드라인」 중 코드로 확인할 수 있는 부분)
 *           /quiz-add 로 문제를 추가한 뒤 이 테스트로 형식을 다시 확인한다.
 * Run     : cd Week07-08-QuizGame  ->  node --test
 *           (Node.js 18 이상, 별도 설치 없음)
 * ===================================================================== */
'use strict';

const test = require('node:test');
const assert = require('node:assert/strict');
const QUIZ = require('../quiz-data.js');

const CATEGORIES = ['한국사', '과학', '지리', '일반상식'];
const LEVELS = ['easy', 'medium', 'hard'];
const SUPERLATIVE = /(가장|최초|최대|최고|최소|최장|유일|제일)/;

test('문제는 40개 이상이고 id는 1부터 중복 없이 이어진다', () => {
  assert.ok(QUIZ.length >= 40, `문제 수 ${QUIZ.length}`);
  const ids = QUIZ.map((q) => q.id);
  assert.equal(new Set(ids).size, ids.length, 'id 중복');
  assert.deepEqual([...ids].sort((a, b) => a - b), ids.map((_, i) => i + 1));
});

test('모든 문제가 CLAUDE.md의 데이터 형식을 따른다', () => {
  for (const q of QUIZ) {
    const where = `#${q.id}`;
    assert.ok(CATEGORIES.includes(q.category), `${where} category`);
    assert.ok(LEVELS.includes(q.difficulty), `${where} difficulty`);
    for (const key of ['question', 'hint', 'explanation']) {
      assert.equal(typeof q[key], 'string', `${where} ${key}`);
      assert.ok(q[key].trim().length > 0, `${where} ${key} 비어 있음`);
    }
    assert.equal(q.options.length, 4, `${where} 보기 4개`);
    assert.equal(new Set(q.options).size, 4, `${where} 보기 중복`);
    assert.ok(Number.isInteger(q.answer) && q.answer >= 0 && q.answer <= 3, `${where} answer`);
  }
});

test('카테고리마다 최소 10문제가 있다', () => {
  for (const c of CATEGORIES) {
    const n = QUIZ.filter((q) => q.category === c).length;
    assert.ok(n >= 10, `${c}: ${n}문제`);
  }
});

test('정답 위치가 한쪽으로 몰리지 않는다 (각 위치 15~35%)', () => {
  const counts = [0, 0, 0, 0];
  QUIZ.forEach((q) => counts[q.answer]++);
  counts.forEach((n, i) => {
    const share = n / QUIZ.length;
    assert.ok(share >= 0.15 && share <= 0.35, `보기 ${i + 1}: ${(share * 100).toFixed(1)}%`);
  });
});

test('힌트가 정답 보기를 그대로 말하지 않는다', () => {
  for (const q of QUIZ) {
    assert.ok(!q.hint.includes(q.options[q.answer]), `#${q.id} 힌트에 정답 "${q.options[q.answer]}" 포함`);
  }
});

test('최상급 표현이 있는 문제는 basis에 적용 기준을 남긴다', () => {
  const missing = QUIZ.filter((q) => SUPERLATIVE.test(q.question) && !q.basis).map((q) => q.id);
  assert.deepEqual(missing, [], `basis 없는 최상급 문제: ${missing.join(', ')}`);
});
