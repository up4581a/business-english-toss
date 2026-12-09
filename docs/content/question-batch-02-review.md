# Question Production Batch 02 — Product Review View

**Status:** Product Review Passed  
**View:** Answer Hidden  
**Purpose:** Review ambiguity, naturalness, and option quality before viewing production metadata.

---

## QB02-001

- **question_id:** `QB02-001`
- **scenario_id:** `IN-005`
- **scenario:** 제안서를 완성하려면 재무팀의 비용 수치가 필요합니다. 제안서 내부 검토는 수요일 오후이며, 수치를 반영하려면 화요일 오후 3시까지 받아야 합니다.
- **prompt:** 재무팀 동료에게 어떤 메시지를 보내는 것이 가장 적절할까요?

- **A.** Could you send the cost figures when you have a chance? The proposal is moving into internal review soon.
- **B.** Please send the cost figures by 3 p.m. Tuesday and confirm that Finance will take responsibility if the proposal review is delayed.
- **C.** Could you send the cost figures by 3 p.m. Tuesday? We need them for the proposal review on Wednesday.

---

## QB02-002

- **question_id:** `QB02-002`
- **scenario_id:** `IN-010`
- **scenario:** 캠페인 문안은 관련 팀 검토를 모두 마쳤고 금요일 게시 전에 상사의 최종 승인만 필요합니다. 승인 여부는 목요일 정오까지 알아야 하며 새로운 아이디어를 모으는 단계는 아닙니다. 현재 작성한 요청은 다음과 같습니다.
- **source_utterance:** `Could you share your thoughts on the campaign copy?`
- **prompt:** 이 요청을 가장 적절하게 고친 것은 무엇일까요?

- **A.** Could you approve the campaign copy by noon Thursday so we can publish it Friday?
- **B.** Could you send any final feedback on the campaign copy by noon Thursday before Friday's publication?
- **C.** The campaign copy is ready to publish Friday unless you raise any concerns by noon Thursday.

---

## QB02-003

- **question_id:** `QB02-003`
- **scenario_id:** `IN-012`
- **scenario:** 서울과 런던의 외부 파트너가 다음 주 30분 통화를 잡아야 합니다. 통화 주간에는 서울이 KST(UTC+9), 런던이 BST(UTC+1)를 사용합니다. 양쪽이 가능한 시간은 화요일 서울 오후 5시·런던 오전 9시와 수요일 서울 오후 6시·런던 오전 10시입니다.
- **prompt:** 어떤 일정 메시지가 가장 적절할까요?

- **A.** Could you send a few times for a 30-minute call next week that work across Seoul and London business hours?
- **B.** Would either Tuesday at 5 p.m. Seoul / 9 a.m. London or Wednesday at 6 p.m. Seoul / 10 a.m. London work?
- **C.** Would Tuesday at 5 p.m. or Wednesday at 6 p.m. work for a 30-minute call next week?

---

## QB02-004

- **question_id:** `QB02-004`
- **scenario_id:** `IN-017`
- **scenario:** 팀원이 고객 FAQ 초안을 목요일까지 작성합니다. 질문 순서는 고객 흐름에 맞게 바꿀 수 있지만 승인된 정책 문구는 변경할 수 없습니다.
- **prompt:** 다음 message fragments를 가장 명확한 순서로 배열한 것은 무엇일까요?

1. `Please draft the customer FAQ by Thursday.`
2. `Within that draft, you can reorganize the questions around the customer journey.`
3. `That flexibility does not extend to the approved policy wording, which must remain unchanged.`

- **A.** `2 → 1 → 3`
- **B.** `1 → 2 → 3`
- **C.** `1 → 3 → 2`

---

## QB02-005

- **question_id:** `QB02-005`
- **scenario_id:** `IN-028`
- **scenario:** 팀원의 초안 의견은 도움이 되지만 없어도 금요일 게시를 진행할 수 있습니다. 의견을 반영하려면 목요일 정오까지 받아야 합니다. 현재 작성한 문장은 다음과 같습니다.
- **source_utterance:** `Please send your comments on the draft by Thursday noon.`
- **prompt:** optional status와 cutoff가 모두 분명하도록 고친 것은 무엇일까요?

- **A.** If you have any comments, please send them by noon Thursday; otherwise, we'll proceed with Friday's publication.
- **B.** Please send your comments by noon Thursday so we can complete the draft and publish it Friday.
- **C.** Comments are welcome whenever you have time, even after Thursday; we'll try to include them before publication.

---

## QB02-006

- **question_id:** `QB02-006`
- **scenario_id:** `IN-035`
- **scenario:** 공유 폴더에 `Proposal_Final_v2`와 `Proposal_Rev_30Sep`가 있고 두 파일 모두 최근 수정됐습니다. 작성자는 어느 파일이 고객 검토본인지 알고 있지만 이름과 수정 시각만으로는 판단할 수 없습니다.
- **prompt:** 작성자에게 무엇을 묻는 것이 가장 적절할까요?

- **A.** Should I use whichever of `Proposal_Final_v2` and `Proposal_Rev_30Sep` was edited most recently?
- **B.** I'll use `Proposal_Final_v2` unless you tell me the client-review version is `Proposal_Rev_30Sep`.
- **C.** Which file is the client-review version: `Proposal_Final_v2` or `Proposal_Rev_30Sep`?

---

## QB02-007

- **question_id:** `QB02-007`
- **scenario_id:** `IN-039`
- **scenario:** 오후 교육 중에는 메시지를 확인할 수 없고 오후 5시에 업무에 복귀합니다. 그 시간 동안 팀 채널의 당직 담당자는 긴급 이슈를 처리할 수 있습니다.
- **prompt:** 팀원에게 어떤 메시지를 보내는 것이 가장 적절할까요?

- **A.** I'll be offline until 5. Send urgent issues directly to me, and I'll reply when I can.
- **B.** I'm offline until 5. For urgent issues, contact the on-call owner in the team channel; otherwise, I'll answer messages after 5.
- **C.** I'll be offline until 5. Please send all questions to the on-call owner in the team channel.

---

## QB02-008

- **question_id:** `QB02-008`
- **scenario_id:** `SU-007`
- **scenario:** 팀은 revised timeline을 내일 오전 고객에게 보내기로 했지만 작성 담당자는 정하지 않았습니다. 당신은 회의 진행자이며 참석자들에게 일방적으로 업무를 배정할 권한은 없습니다.
- **prompt:** 회의를 마치기 전에 어떻게 말하는 것이 가장 적절할까요?

- **A.** Who will own the revised timeline, and can it be ready for the client by tomorrow morning?
- **B.** Let's make sure the revised timeline is ready to send to the client tomorrow morning.
- **C.** I'll ask the account team to prepare the revised timeline for tomorrow morning's client update.

---

## QB02-009

- **question_id:** `QB02-009`
- **scenario_id:** `SU-013`
- **scenario:** 동료는 응답률이 5% 낮아진 것이 고객이 새 디자인을 싫어한다는 증거라고 말합니다. 확인된 사실은 응답률 변화뿐이고 원인은 아직 조사하지 않았습니다.
- **prompt:** 현재 evidence status를 가장 정확히 표현한 문장은 무엇일까요?

- **A.** The response rate is down 5%, which confirms that customers are reacting negatively to the new design.
- **B.** The response rate is down 5%, but we should treat the design as unrelated unless we find evidence otherwise.
- **C.** Response rate is down 5%. The design may be a factor, but we haven't confirmed the cause.

---

## QB02-010

- **question_id:** `QB02-010`
- **scenario_id:** `SU-015`
- **scenario:** 상사는 금요일 납품이 가능하다고 말하지만 공급업체는 월요일 이전에는 출고할 수 없다고 서면으로 확인했습니다. 회의에서는 오늘 고객에게 전달할 일정을 확정해야 합니다.
- **prompt:** 어떻게 이견을 제시하는 것이 가장 적절할까요?

- **A.** I'm slightly concerned Friday could be difficult; perhaps we should double-check the timing with the vendor.
- **B.** I don't think Friday is feasible. The vendor has confirmed in writing that dispatch can't happen before Monday.
- **C.** You're overlooking a clear written confirmation: the vendor cannot dispatch anything before Monday.

---

## QB02-011

- **question_id:** `QB02-011`
- **scenario_id:** `SU-024`
- **scenario:** 통화 음질이 좋지 않아 상대가 `regional version`과 `original version` 중 어느 파일을 요청했는지 확실하지 않습니다. 이 한 가지를 확인하면 바로 답할 수 있습니다.
- **prompt:** 가장 먼저 무엇을 묻는 것이 좋을까요?

- **A.** Just to make sure I heard you correctly, did you say the regional version or the original version?
- **B.** Could you repeat everything you just said about the file and what you need from us?
- **C.** I'll send the regional version now, unless you meant the original one instead.

---

## QB02-012

- **question_id:** `QB02-012`
- **scenario_id:** `SU-028`
- **scenario:** 동료가 회의에서 옵션 B를 강하게 선호하지만 판단 이유는 말하지 않았습니다. 결정 전에 그 기준을 알면 두 option을 같은 기준으로 비교할 수 있습니다.
- **prompt:** 동료의 reasoning을 가장 효과적으로 끌어내는 문장은 무엇일까요?

- **A.** You've dismissed option A pretty quickly—so what's wrong with it?
- **B.** What makes B the stronger option for you?
- **C.** Is B your preference mainly because it will be faster to implement?

---

## QB02-013

- **question_id:** `QB02-013`
- **scenario_id:** `SU-036`
- **scenario:** 파트너는 여섯 개 안건을 놓고 지금 45분 논의를 원하지만 20분 뒤 다른 고객 통화가 있어 이 통화에 실제 사용할 수 있는 시간은 15분입니다. 안건 중 두 개는 오늘 상대와 합의해야 하고, 나머지 네 개는 통화 후 자료를 확인하면 답할 수 있습니다.
- **prompt:** 통화에서 어떻게 답하는 것이 가장 적절할까요?

- **A.** I have 15 minutes, but let's start with all six items and see how far we get before my next call.
- **B.** I have 15 minutes, so let's cover the four factual items now and schedule another meeting for the two decisions.
- **C.** I have 15 minutes. Let's use it for the two decisions, and I'll send answers on the four factual items afterward.

---

## QB02-014

- **question_id:** `QB02-014`
- **scenario_id:** `HI-003`
- **scenario:** 고객과의 화상 회의에서 고객은 오류가 우리 회사의 연동 때문에 생겼다고 주장합니다. 현재 양측 로그는 일부만 확보됐고 어느 쪽이 원인인지 판단할 수 없습니다. 전체 로그는 오늘 함께 비교할 수 있습니다.
- **prompt:** 고객의 주장에 회의에서 즉시 어떻게 답하는 것이 가장 적절할까요?

- **A.** We haven't confirmed a problem in our integration, so the cause is probably in your environment.
- **B.** That's one possibility, but the partial logs don't confirm the source yet. Let's compare the complete logs together today.
- **C.** You're right—our integration caused the issue. We'll take responsibility while both teams complete the log review.

---

## QB02-015

- **question_id:** `QB02-015`
- **scenario_id:** `HI-010`
- **scenario:** 고객에게 잘못된 가격표를 보낸 사실을 발송 직후 확인했습니다. 고객은 아직 회신하지 않았고 올바른 파일은 준비돼 있습니다. 이전 메일은 다음과 같습니다.
- **source_utterance:** `Please see the price list attached.`
- **prompt:** correction message로 가장 적절하게 고친 것은 무엇일까요?

- **A.** Sorry, the attachment may contain some outdated pricing. I'll confirm which version to use shortly.
- **B.** We've updated the pricing since my last email. Please use the new attachment instead.
- **C.** Please disregard the previous attachment and use the corrected price list attached here.

---

## QB02-016

- **question_id:** `QB02-016`
- **scenario_id:** `HI-011`
- **scenario:** 프로젝트가 승인 예산을 12% 초과할 것이 확정됐습니다. 아직 남은 범위의 작업은 시작되지 않았으며, 범위를 줄이면 초과 폭을 4%로 낮출 수 있습니다. 전체 범위를 유지하려면 추가 승인이 필요하고, 당신에게는 그 승인 권한이 없습니다. 남은 작업 계획을 확정하려면 이번 회의에서 방향을 정해야 합니다.
- **prompt:** 상사에게 어떻게 보고하는 것이 가장 적절할까요?

- **A.** We're projected to exceed the approved budget by 12%. We can reduce the remaining scope and bring that down to 4%, or seek approval to retain the full scope.
- **B.** We're projected to exceed the budget by 12%, but reducing scope could bring it to 4%. Let's monitor it before deciding whether approval is needed.
- **C.** We're projected to exceed the budget by 12%. I'll retain the full scope and secure the additional approval rather than reduce it to 4%.

---

## QB02-017

- **question_id:** `QB02-017`
- **scenario_id:** `HI-015`
- **scenario:** 필수 테스트 두 개가 실패했지만 상사는 오늘 출시하자고 합니다. quality gate를 통과하지 않은 출시를 승인할 권한은 없고, 내일 재검사 후 다시 결정할 수 있습니다.
- **prompt:** 회의에서 어떻게 답하는 것이 가장 적절할까요?

- **A.** I'm concerned about launching with two failed tests. I'd prefer to retest tomorrow, but we can proceed today if the schedule requires it.
- **B.** We can launch today if we monitor closely and roll back if either failed test causes an issue.
- **C.** We can't release while the required tests are failing. We can retest tomorrow and make the launch decision then.

---

## QB02-018

- **question_id:** `QB02-018`
- **scenario_id:** `HI-024`
- **scenario:** 상사가 위험 보고가 늦었다고 지적합니다. 당신은 위험을 하루 전에 알고도 해결될 것 같아 공유하지 않았고, 그 판단이 팀의 reporting threshold를 어긴 것이 맞습니다.
- **prompt:** 어떻게 답하는 것이 가장 적절할까요?

- **A.** I expected the issue to be resolved, so I didn't want to escalate a risk that might disappear.
- **B.** You're right—I should have flagged the risk when it reached the threshold. Going forward, I'll flag risks as soon as they reach that threshold.
- **C.** I apologize. This won't happen again, and I'll make sure every possible risk is reported immediately.

---

## QB02-019

- **question_id:** `QB02-019`
- **scenario_id:** `HI-030`
- **scenario:** 생산 오류가 고객 주문 40건에 영향을 주고 있습니다. 현장팀만으로는 오늘 운송사 마감 전에 복구할 수 없습니다. 추가 인력 두 명을 지금 투입하면 오늘 출고가 가능하고, 관리자는 그 인력을 재배정할 수 있습니다. 현재 작성한 메시지는 다음과 같습니다.
- **source_utterance:** `Urgent: there's a production problem. Please help ASAP.`
- **prompt:** 이 escalation을 가장 적절하게 고친 것은 무엇일까요?

- **A.** A production error is affecting 40 orders. We need two additional people now to keep today's dispatch on schedule.
- **B.** A production error is affecting 40 orders. Please reassign two people now; that will guarantee today's dispatch.
- **C.** A production error is affecting 40 orders, but the field team will keep working toward today's carrier cutoff before we request extra people.

---

## QB02-020

- **question_id:** `QB02-020`
- **scenario_id:** `HI-036`
- **scenario:** 고객이 팀원이 통화에서 무례했다고 항의합니다. 아직 통화 기록을 듣지 못해 실제 발언은 확인되지 않았지만 오늘 오후 4시까지 검토하고 후속 조치를 알려줄 수 있습니다.
- **prompt:** complaint의 seriousness와 evidence status를 가장 정확히 표현한 문장은 무엇일까요?

- **A.** I'm sure there was a misunderstanding; that colleague is usually very professional with clients.
- **B.** I'm sorry our colleague was rude. We'll address the behavior with them today and update you.
- **C.** I understand why that interaction was concerning. I'll review the call and update you by 4 p.m. today.

---

