# Business English Daily Quiz — Question Production Batch 02

**Status:** Product Review Passed  
**Production date:** 2026-10-02  
**Source:** 20 fixed scenarios from the approved Scenario Bank v1, excluding the approved Pilot 20 and Batch 01  
**Scope:** Second scale-production batch only; the remaining 60 scenarios are not produced here

The fixed UI action is **[내 표현에 저장]**. Each `save_target` is internal metadata for that action. `unique_answer_basis` and `target_customer_choice_reason` are internal production metadata, not learner-facing copy.

---

## QB02-001 · Request a dependency with a usable deadline

- **question_id:** `QB02-001`
- **scenario_id:** `IN-005`
- **stage:** `Inbox`
- **question_type:** `Best Response`
- **difficulty:** `2`
- **scenario_text:** 제안서를 완성하려면 재무팀의 비용 수치가 필요합니다. 제안서 내부 검토는 수요일 오후이며, 수치를 반영하려면 화요일 오후 3시까지 받아야 합니다.
- **prompt:** 재무팀 동료에게 어떤 메시지를 보내는 것이 가장 적절할까요?

- **A.** Could you send the cost figures when you have a chance? The proposal is moving into internal review soon.
- **B.** Please send the cost figures by 3 p.m. Tuesday and confirm that Finance will take responsibility if the proposal review is delayed.
- **C.** Could you send the cost figures by 3 p.m. Tuesday? We need them for the proposal review on Wednesday.

- **correct_option:** `C`
- **distractor_types:** `A = missing usable deadline`; `B = adds an unnecessary blame commitment`
- **option_A_rationale:** 필요한 input과 목적은 전달하지만 `when you have a chance`와 `soon`으로 실제 cutoff를 알 수 없는 `missing usable deadline`이다.
- **option_B_rationale:** deadline은 명확하지만 아직 발생하지 않은 delay의 책임을 재무팀에 미리 확인시키는 `adds an unnecessary blame commitment`다.
- **option_C_rationale:** 필요한 수치, usable deadline, 다음 review와의 dependency를 한 번에 전달한다.
- **option_A_target_customer_choice_reason:** 동료에게 재촉하는 인상을 피하면서 협조를 구하는 편이 관계에 안전하다고 느낄 수 있다.
- **option_B_target_customer_choice_reason:** 제안서 일정이 다른 팀 input에 달려 있으므로 책임까지 분명히 해야 한다고 생각할 수 있다.
- **unique_answer_basis:** decisive fact = the figures are required by 3 p.m. Tuesday for Wednesday's proposal review; tested function = make a dependency request actionable by combining the exact input, deadline, and business reason without adding blame.
- **answer_explanation:** C는 상대가 무엇을 언제까지 보내야 하고 왜 그 시간이 필요한지 바로 알게 한다. 명확한 request에는 future blame이나 vague politeness가 필요하지 않다.
- **key_expression:** `We need them for...`
- **expression_note:** request deadline을 다음 업무 단계와 연결해 urgency를 설명하는 짧은 dependency frame이다.
- **reusable_pattern:** `Could you send X by [time]? We need it for Y.`
- **save_target:** `We need it for Y.`
- **tags:** `dependency-request`, `deadline`, `internal-email`, `peer`, `actionability`

### Answer screen

- **Correct / Incorrect:** 정답은 **C**입니다.
- **Why it works:** C는 정확한 input과 Tuesday 3 p.m. cutoff를 Wednesday review에 연결합니다. 필요한 urgency를 blame 없이 설명합니다.
- **Contrast:** A = no usable cutoff · B = adds blame
- **Take this with you:** `Could you send the figures by 3 p.m.? We need them for tomorrow's review.`
- **save_target:** `We need it for Y.`

### Review variant

- **review_scenario:** 목요일 고객 통화를 준비하려면 영업팀의 forecast가 수요일 오후 2시까지 필요합니다.
- **recall_prompt:** input, deadline, business reason을 한 번에 요청해 보세요. **[정답 보기]**
- **response:** `Could you send the forecast by 2 p.m. Wednesday? We need it for Thursday's client call.`
- **reusable_pattern:** `Could you send X by [time]? We need it for Y.`

---

## QB02-002 · Ask for approval instead of open-ended feedback

- **question_id:** `QB02-002`
- **scenario_id:** `IN-010`
- **stage:** `Inbox`
- **question_type:** `Best Revision`
- **difficulty:** `1`
- **scenario_text:** 캠페인 문안은 관련 팀 검토를 모두 마쳤고 금요일 게시 전에 상사의 최종 승인만 필요합니다. 승인 여부는 목요일 정오까지 알아야 하며 새로운 아이디어를 모으는 단계는 아닙니다. 현재 작성한 요청은 다음과 같습니다.
- **source_utterance:** `Could you share your thoughts on the campaign copy?`
- **prompt:** 이 요청을 가장 적절하게 고친 것은 무엇일까요?

- **A.** Could you approve the campaign copy by noon Thursday so we can publish it Friday?
- **B.** Could you send any final feedback on the campaign copy by noon Thursday before Friday's publication?
- **C.** The campaign copy is ready to publish Friday unless you raise any concerns by noon Thursday.

- **correct_option:** `A`
- **distractor_types:** `B = asks for feedback instead of a decision`; `C = treats silence as approval`
- **option_A_rationale:** 필요한 yes/no approval과 decision deadline, 다음 게시 행동을 명확히 요청한다.
- **option_B_rationale:** 필요한 것은 최종 승인인데 다시 open-ended feedback을 요청하는 `asks for feedback instead of a decision`이다.
- **option_C_rationale:** 상사의 명시적 승인이 필요한데 objection이 없으면 승인된 것으로 간주하는 `treats silence as approval`이다.
- **option_B_target_customer_choice_reason:** 최종 단계에서도 manager가 수정 의견을 줄 수 있으므로 feedback을 넓게 받는 편이 안전하다고 느낄 수 있다.
- **option_C_target_customer_choice_reason:** deadline까지 우려가 없으면 진행한다고 알리는 방식이 빠른 decision process로 보일 수 있다.
- **unique_answer_basis:** decisive fact = all reviews are complete and explicit manager approval is the only remaining decision by noon Thursday; tested function = request approval rather than feedback or approval-by-silence.
- **answer_explanation:** A는 `thoughts`의 범위를 넓히지 않고 필요한 approval decision을 직접 요청한다. 명시적 승인 없이 silence를 permission으로 바꾸지도 않는다.
- **key_expression:** `Could you approve X by [time]?`
- **expression_note:** feedback이 아니라 formal go/no-go decision이 필요할 때 쓰는 approval request다.
- **reusable_pattern:** `Could you approve X by [time] so we can Y?`
- **save_target:** `Could you approve X by [time]?`
- **tags:** `approval-request`, `feedback-vs-approval`, `upward-email`, `deadline`, `best-revision`

### Answer screen

- **Correct / Incorrect:** 정답은 **A**입니다.
- **Why it works:** 남은 일은 아이디어 수집이 아니라 최종 승인입니다. A는 decision과 deadline을 정확한 동사 `approve`로 요청합니다.
- **Contrast:** B = asks for feedback · C = assumes approval from silence
- **Take this with you:** `Could you approve the copy by noon Thursday?`
- **save_target:** `Could you approve X by [time]?`

### Review variant

- **review_scenario:** 홈페이지 문구는 모든 검토를 마쳤고 화요일 배포 전에 상사의 최종 승인만 남았습니다.
- **recall_prompt:** feedback이 아니라 approval decision을 요청해 보세요. **[정답 보기]**
- **response:** `Could you approve the homepage copy by noon Monday so we can publish it Tuesday?`
- **reusable_pattern:** `Could you approve X by [time] so we can Y?`

---

## QB02-003 · Offer meeting times with both time zones visible

- **question_id:** `QB02-003`
- **scenario_id:** `IN-012`
- **stage:** `Inbox`
- **question_type:** `Best Response`
- **difficulty:** `1`
- **scenario_text:** 서울과 런던의 외부 파트너가 다음 주 30분 통화를 잡아야 합니다. 통화 주간에는 서울이 KST(UTC+9), 런던이 BST(UTC+1)를 사용합니다. 양쪽이 가능한 시간은 화요일 서울 오후 5시·런던 오전 9시와 수요일 서울 오후 6시·런던 오전 10시입니다.
- **prompt:** 어떤 일정 메시지가 가장 적절할까요?

- **A.** Could you send a few times for a 30-minute call next week that work across Seoul and London business hours?
- **B.** Would either Tuesday at 5 p.m. Seoul / 9 a.m. London or Wednesday at 6 p.m. Seoul / 10 a.m. London work?
- **C.** Would Tuesday at 5 p.m. or Wednesday at 6 p.m. work for a 30-minute call next week?

- **correct_option:** `B`
- **distractor_types:** `A = shifts the coordination burden`; `C = omits the time-zone reference`
- **option_A_rationale:** 발신자가 이미 계산한 feasible options를 주지 않고 상대에게 다시 시간 조율을 맡기는 `shifts the coordination burden`이다.
- **option_B_rationale:** 두 concrete option에 각 지역 시간을 함께 표시해 상대가 즉시 선택할 수 있게 한다.
- **option_C_rationale:** 같은 숫자가 어느 지역 시간인지 알 수 없어 다시 확인이 필요한 `omits the time-zone reference`다.
- **option_A_target_customer_choice_reason:** 상대 일정이 더 복잡할 수 있으므로 먼저 가능한 시간을 받는 편이 배려라고 생각할 수 있다.
- **option_C_target_customer_choice_reason:** 두 사람이 각자의 지역 시간을 알고 있으므로 시간대 표시는 불필요하다고 느낄 수 있다.
- **unique_answer_basis:** decisive fact = two cross-time-zone options have already been calculated; tested function = present complete date, time, and location references so the recipient can choose without another coordination round.
- **answer_explanation:** B는 두 사람에게 같은 순간을 각 지역 시간으로 보여 준다. 국제 일정에서는 시간 숫자만 쓰면 concise해도 actionable하지 않다.
- **key_expression:** `Would either X or Y work for you?`
- **expression_note:** 계산된 두 일정안을 완전한 time-zone pair로 제시하는 scheduling frame이다.
- **reusable_pattern:** `Would either [time + zone] or [time + zone] work for you?`
- **save_target:** `Would either X or Y work for you?`
- **tags:** `scheduling`, `time-zone`, `external-partner`, `email`, `choice`

### Answer screen

- **Correct / Incorrect:** 정답은 **B**입니다.
- **Why it works:** B는 두 option을 양쪽 지역 시간으로 완성해 한 번에 선택할 수 있게 합니다.
- **Contrast:** A = sends the work back · C = leaves the zone unclear
- **Take this with you:** `Would either Tuesday at 5 p.m. Seoul / 9 a.m. London or Wednesday at 6 p.m. Seoul / 10 a.m. London work?`
- **save_target:** `Would either X or Y work for you?`

### Review variant

- **review_scenario:** 싱가포르와 뉴욕 팀이 통화해야 합니다. 통화 주간에는 싱가포르가 UTC+8, 뉴욕이 EDT(UTC-4)를 사용하며, 양쪽이 가능한 두 option을 이미 계산했습니다.
- **recall_prompt:** 각 option의 두 지역 시간을 모두 보여 주세요. **[정답 보기]**
- **response:** `Would either Tuesday at 9 p.m. Singapore / 9 a.m. New York or Wednesday at 10 p.m. Singapore / 10 a.m. New York work?`
- **reusable_pattern:** `Would either [time + zone] or [time + zone] work for you?`

---

## QB02-004 · Sequence delegation with a clear decision boundary

- **question_id:** `QB02-004`
- **scenario_id:** `IN-017`
- **stage:** `Inbox`
- **question_type:** `Order the Message`
- **difficulty:** `1`
- **scenario_text:** 팀원이 고객 FAQ 초안을 목요일까지 작성합니다. 질문 순서는 고객 흐름에 맞게 바꿀 수 있지만 승인된 정책 문구는 변경할 수 없습니다.
- **prompt:** 다음 message fragments를 가장 명확한 순서로 배열한 것은 무엇일까요?

1. `Please draft the customer FAQ by Thursday.`
2. `Within that draft, you can reorganize the questions around the customer journey.`
3. `That flexibility does not extend to the approved policy wording, which must remain unchanged.`

- **A.** `2 → 1 → 3`
- **B.** `1 → 2 → 3`
- **C.** `1 → 3 → 2`

- **correct_option:** `B`
- **distractor_types:** `A = uses a forward reference before the task`; `C = names a flexibility boundary before introducing the flexibility`
- **option_A_rationale:** `that draft`가 가리키는 task를 먼저 소개하지 않는 `uses a forward reference before the task`다.
- **option_B_rationale:** deliverable·deadline을 제시한 뒤 재량 범위와 그 boundary를 순서대로 연결한다.
- **option_C_rationale:** `That flexibility`가 무엇인지 말하기 전에 boundary부터 제시하는 `names a flexibility boundary before introducing the flexibility`다.
- **option_A_target_customer_choice_reason:** 팀원의 재량을 먼저 강조하면 delegation이 덜 지시적으로 들릴 수 있다고 생각할 수 있다.
- **option_C_target_customer_choice_reason:** 바꿀 수 없는 policy wording을 task 직후 먼저 강조하는 편이 risk를 줄인다고 느낄 수 있다.
- **unique_answer_basis:** decisive fact = the task has one flexible element and one fixed element; tested function = order delegation so `that draft` and `that flexibility` have clear antecedents and the authority boundary is unambiguous.
- **answer_explanation:** B만 task → allowed discretion → limit 순으로 reference가 자연스럽게 이어진다. 재량과 boundary를 함께 말하되 antecedent를 거꾸로 두지 않는다.
- **key_expression:** `That flexibility does not extend to...`
- **expression_note:** 허용한 재량의 범위를 특정 항목 앞에서 명확히 닫는 표현이다.
- **reusable_pattern:** `Please X by Y. Within that work, you can decide A. That flexibility does not extend to B.`
- **save_target:** `That flexibility does not extend to...`
- **tags:** `delegation`, `authority-boundary`, `message-order`, `team-member`, `reference-clarity`

### Answer screen

- **Correct / Incorrect:** 정답은 **B**입니다.
- **Why it works:** B는 task를 먼저 특정한 뒤 재량과 boundary를 연결합니다. `that draft`와 `that flexibility`의 referent도 분명합니다.
- **Take this with you:** `That flexibility does not extend to the approved wording.`
- **save_target:** `That flexibility does not extend to...`

### Review variant

- **review_scenario:** 팀원이 금요일까지 onboarding checklist를 작성합니다. 단계 순서는 바꿀 수 있지만 compliance 문구는 수정할 수 없습니다.
- **recall_prompt:** task → discretion → boundary 순서로 떠올려 보세요. **[정답 보기]**
- **response:** `Please draft the checklist by Friday. Within that draft, you can reorder the steps. That flexibility does not extend to the compliance wording.`
- **reusable_pattern:** `Please X by Y. Within that work, you can decide A. That flexibility does not extend to B.`

---

## QB02-005 · Mark feedback as optional but time-bounded

- **question_id:** `QB02-005`
- **scenario_id:** `IN-028`
- **stage:** `Inbox`
- **question_type:** `Best Revision`
- **difficulty:** `2`
- **scenario_text:** 팀원의 초안 의견은 도움이 되지만 없어도 금요일 게시를 진행할 수 있습니다. 의견을 반영하려면 목요일 정오까지 받아야 합니다. 현재 작성한 문장은 다음과 같습니다.
- **source_utterance:** `Please send your comments on the draft by Thursday noon.`
- **prompt:** optional status와 cutoff가 모두 분명하도록 고친 것은 무엇일까요?

- **A.** If you have any comments, please send them by noon Thursday; otherwise, we'll proceed with Friday's publication.
- **B.** Please send your comments by noon Thursday so we can complete the draft and publish it Friday.
- **C.** Comments are welcome whenever you have time, even after Thursday; we'll try to include them before publication.

- **correct_option:** `A`
- **distractor_types:** `B = frames optional input as blocking`; `C = creates an open-ended feedback window`
- **option_A_rationale:** comments가 optional임을 유지하면서 반영 가능한 cutoff와 그 이후 행동을 명확히 한다.
- **option_B_rationale:** comment가 없으면 draft를 완성하거나 게시할 수 없는 것처럼 만드는 `frames optional input as blocking`이다.
- **option_C_rationale:** 목요일 이후 의견도 반영할 수 있다는 기대를 만드는 `creates an open-ended feedback window`다.
- **option_B_target_customer_choice_reason:** 의견을 받아야 완성도가 높아지므로 사실상 required review처럼 요청하는 편이 안전하다고 느낄 수 있다.
- **option_C_target_customer_choice_reason:** 팀원의 일정을 존중하면서 가능한 한 늦게 온 의견도 반영하고 싶을 수 있다.
- **unique_answer_basis:** decisive fact = comments are optional but can be incorporated only by noon Thursday; tested function = combine a non-blocking invitation, real cutoff, and default next action without turning input into a requirement.
- **answer_explanation:** A는 의견을 강제하지 않으면서도 Thursday noon 이후에는 Friday publication을 진행한다는 default를 보여 준다.
- **key_expression:** `otherwise, we'll proceed with...`
- **expression_note:** optional input의 cutoff가 지나면 실행할 default action을 분명히 한다.
- **reusable_pattern:** `If you have any comments, please send them by X; otherwise, we'll proceed with Y.`
- **save_target:** `Otherwise, we'll proceed with Y.`
- **tags:** `optional-input`, `cutoff`, `internal-email`, `feedback`, `best-revision`

### Answer screen

- **Correct / Incorrect:** 정답은 **A**입니다.
- **Why it works:** A는 comments가 선택 사항임을 유지하면서 반영 cutoff와 이후 publication을 명확히 합니다.
- **Contrast:** B = makes input mandatory · C = leaves the window open
- **Take this with you:** `If you have comments, please send them by noon; otherwise, we'll proceed.`
- **save_target:** `Otherwise, we'll proceed with Y.`

### Review variant

- **review_scenario:** 발표자료에 대한 동료 의견은 선택 사항이지만 화요일 오후 이후에는 반영할 시간이 없습니다.
- **recall_prompt:** optional input과 real cutoff를 함께 전달해 보세요. **[정답 보기]**
- **response:** `If you have any comments, please send them by 2 p.m. Tuesday; otherwise, we'll proceed with the current slides.`
- **reusable_pattern:** `If you have any comments, please send them by X; otherwise, we'll proceed with Y.`

---

## QB02-006 · Identify the authoritative file without guessing

- **question_id:** `QB02-006`
- **scenario_id:** `IN-035`
- **stage:** `Inbox`
- **question_type:** `Choose the Follow-up`
- **difficulty:** `1`
- **scenario_text:** 공유 폴더에 `Proposal_Final_v2`와 `Proposal_Rev_30Sep`가 있고 두 파일 모두 최근 수정됐습니다. 작성자는 어느 파일이 고객 검토본인지 알고 있지만 이름과 수정 시각만으로는 판단할 수 없습니다.
- **prompt:** 작성자에게 무엇을 묻는 것이 가장 적절할까요?

- **A.** Should I use whichever of `Proposal_Final_v2` and `Proposal_Rev_30Sep` was edited most recently?
- **B.** I'll use `Proposal_Final_v2` unless you tell me the client-review version is `Proposal_Rev_30Sep`.
- **C.** Which file is the client-review version: `Proposal_Final_v2` or `Proposal_Rev_30Sep`?

- **correct_option:** `C`
- **distractor_types:** `A = substitutes edit time for authority`; `B = defaults to an unsupported version guess`
- **option_A_rationale:** authoritative status 대신 최근 수정 시각을 decision rule로 제안하는 `substitutes edit time for authority`다.
- **option_B_rationale:** 확인 전 한 파일을 default로 사용하겠다는 `defaults to an unsupported version guess`다.
- **option_C_rationale:** 모호한 `latest`나 filename convention에 기대지 않고 두 실제 파일 중 authoritative version을 직접 확인한다.
- **option_A_target_customer_choice_reason:** 가장 최근 수정 파일이 일반적으로 최신본이므로 timestamp로 판단해도 된다고 생각할 수 있다.
- **option_B_target_customer_choice_reason:** `Final`이라는 이름이 더 명확해 보여 빠르게 진행하면서 반대가 있을 때만 수정하고 싶을 수 있다.
- **unique_answer_basis:** decisive fact = both files are recent and only the author knows the authoritative client-review version; tested function = ask a named either/or version question instead of inferring authority from metadata.
- **answer_explanation:** C는 두 파일을 정확히 이름으로 제시해 author가 authoritative version을 바로 지정하게 한다. 최근 수정이나 `Final` label은 권한 근거가 아니다.
- **key_expression:** `Which file is the X version: A or B?`
- **expression_note:** file ambiguity를 abstract한 `latest` 대신 실제 filename choice로 바꾼다.
- **reusable_pattern:** `Which file is the X version: A or B?`
- **save_target:** `Which file is the X version?`
- **tags:** `version-control`, `file-authority`, `email`, `global-colleague`, `clarification`

### Answer screen

- **Correct / Incorrect:** 정답은 **C**입니다.
- **Why it works:** C는 두 후보를 직접 이름으로 제시해 authoritative file을 확인합니다. filename과 edit time을 추측 근거로 쓰지 않습니다.
- **Contrast:** A = uses the wrong criterion · B = guesses a default
- **Take this with you:** `Which file is the client-review version: A or B?`
- **save_target:** `Which file is the X version?`

### Review variant

- **review_scenario:** 폴더에 `Budget_Final`과 `Budget_Approved`가 있고 둘 다 오늘 수정됐습니다. 작성자만 승인본을 알고 있습니다.
- **recall_prompt:** 두 filename을 직접 제시해 authoritative version을 확인해 보세요. **[정답 보기]**
- **response:** `Which file is the approved budget version: Budget_Final or Budget_Approved?`
- **reusable_pattern:** `Which file is the X version: A or B?`

---

## QB02-007 · Set an availability boundary with an urgent route

- **question_id:** `QB02-007`
- **scenario_id:** `IN-039`
- **stage:** `Inbox`
- **question_type:** `Best Response`
- **difficulty:** `2`
- **scenario_text:** 오후 교육 중에는 메시지를 확인할 수 없고 오후 5시에 업무에 복귀합니다. 그 시간 동안 팀 채널의 당직 담당자는 긴급 이슈를 처리할 수 있습니다.
- **prompt:** 팀원에게 어떤 메시지를 보내는 것이 가장 적절할까요?

- **A.** I'll be offline until 5. Send urgent issues directly to me, and I'll reply when I can.
- **B.** I'm offline until 5. For urgent issues, contact the on-call owner in the team channel; otherwise, I'll answer messages after 5.
- **C.** I'll be offline until 5. Please send all questions to the on-call owner in the team channel.

- **correct_option:** `B`
- **distractor_types:** `A = routes urgent work to an unavailable person`; `C = overloads the urgent route with nonurgent work`
- **option_A_rationale:** offline이라고 알리면서도 urgent issue를 자신에게 보내라고 해 실제 coverage를 막는 `routes urgent work to an unavailable person`이다.
- **option_B_rationale:** offline period, urgent route, nonurgent response time을 서로 구분해 전달한다.
- **option_C_rationale:** 당직 담당자가 처리해야 할 긴급 이슈와 일반 질문을 구분하지 않는 `overloads the urgent route with nonurgent work`다.
- **option_A_target_customer_choice_reason:** urgent issue는 평소 담당자가 직접 받아야 책임을 유지할 수 있다고 생각할 수 있다.
- **option_C_target_customer_choice_reason:** 부재 중 모든 질문을 한 대체 담당자에게 모으면 팀원이 경로를 고민하지 않아도 된다고 느낄 수 있다.
- **unique_answer_basis:** decisive fact = the speaker cannot read messages until 5 and the on-call owner can cover urgent issues during that period; tested function = route urgent work to available coverage while setting a separate response expectation for ordinary messages.
- **answer_explanation:** B는 unavailable status를 약화하지 않으면서 업무가 멈추지 않을 urgent route를 제공한다. firm boundary와 useful coverage는 함께 갈 수 있다.
- **key_expression:** `For urgent issues, contact...; otherwise...`
- **expression_note:** urgency에 따라 channel과 response time을 분리하는 availability frame이다.
- **reusable_pattern:** `I'll be offline until X. For urgent issues, contact Y; otherwise, I'll respond after Z.`
- **save_target:** `For urgent issues, contact Y; otherwise...`
- **tags:** `availability-boundary`, `urgent-route`, `messenger`, `team-member`, `firmness`

### Answer screen

- **Correct / Incorrect:** 정답은 **B**입니다.
- **Why it works:** B는 5시까지의 boundary와 실제 urgent route를 동시에 제공합니다. nonurgent question의 response time도 분명합니다.
- **Contrast:** A = sends urgent work to someone offline · C = sends every question to urgent coverage
- **Take this with you:** `For urgent issues, contact the on-call owner; otherwise, I'll reply after 5.`
- **save_target:** `For urgent issues, contact Y; otherwise...`

### Review variant

- **review_scenario:** 오전 workshop 중에는 답할 수 없지만 정오 이후 일반 질문에 답할 수 있습니다. 긴급 장애는 support channel이 처리합니다.
- **recall_prompt:** unavailable period와 urgent route를 나누어 말해 보세요. **[정답 보기]**
- **response:** `I'll be offline until noon. For urgent incidents, use the support channel; otherwise, I'll respond this afternoon.`
- **reusable_pattern:** `I'll be offline until X. For urgent issues, contact Y; otherwise, I'll respond after Z.`

---

## QB02-008 · Ask the group to confirm an action owner

- **question_id:** `QB02-008`
- **scenario_id:** `SU-007`
- **stage:** `Speak Up`
- **question_type:** `Best Response`
- **difficulty:** `1`
- **scenario_text:** 팀은 revised timeline을 내일 오전 고객에게 보내기로 했지만 작성 담당자는 정하지 않았습니다. 당신은 회의 진행자이며 참석자들에게 일방적으로 업무를 배정할 권한은 없습니다.
- **prompt:** 회의를 마치기 전에 어떻게 말하는 것이 가장 적절할까요?

- **A.** Who will own the revised timeline, and can it be ready for the client by tomorrow morning?
- **B.** Let's make sure the revised timeline is ready to send to the client tomorrow morning.
- **C.** I'll ask the account team to prepare the revised timeline for tomorrow morning's client update.

- **correct_option:** `A`
- **distractor_types:** `B = leaves ownership collective`; `C = assigns an owner without confirmation or authority`
- **option_A_rationale:** deliverable과 timing을 유지하면서 group이 explicit owner를 확정하도록 요청한다.
- **option_B_rationale:** deadline은 반복하지만 누가 할지는 `we` 뒤에 남기는 `leaves ownership collective`다.
- **option_C_rationale:** 회의 합의나 권한 없이 특정 팀에 task를 넘기는 `assigns an owner without confirmation or authority`다.
- **option_B_target_customer_choice_reason:** 팀 전체가 이미 action을 이해하므로 deadline을 다시 확인하면 자연스럽게 누군가 맡을 것이라고 생각할 수 있다.
- **option_C_target_customer_choice_reason:** client timeline은 account team 업무로 보이므로 facilitator가 owner를 정해 회의를 빨리 닫고 싶을 수 있다.
- **unique_answer_basis:** decisive fact = an owner is still missing and the facilitator cannot assign one unilaterally; tested function = turn a collective action into an explicit owner-and-deadline confirmation.
- **answer_explanation:** A는 누구에게나 task를 떠넘기지 않고 ownership 결정을 회의 안에서 닫는다. `Who will own...`은 collective intention을 accountable action으로 바꾼다.
- **key_expression:** `Who will own X?`
- **expression_note:** 회의에서 합의된 action에 named ownership이 없을 때 쓰는 직접적인 closure question이다.
- **reusable_pattern:** `Who will own X, and can we have it by Y?`
- **save_target:** `Who will own X?`
- **tags:** `action-owner`, `meeting-close`, `peer`, `deadline`, `directness`

### Answer screen

- **Correct / Incorrect:** 정답은 **A**입니다.
- **Why it works:** timeline 발송에는 owner가 필요하지만 facilitator가 임의로 정할 수는 없습니다. A는 group이 owner와 timing을 함께 확정하게 합니다.
- **Contrast:** B = collective ownership · C = unilateral assignment
- **Take this with you:** `Who will own the revised timeline?`
- **save_target:** `Who will own X?`

### Review variant

- **review_scenario:** 회의에서 금요일까지 고객 Q&A를 보내기로 했지만 작성자는 아직 없습니다. 진행자는 누구에게도 일방적으로 배정할 권한이 없습니다.
- **recall_prompt:** owner와 deadline을 회의에서 확정해 보세요. **[정답 보기]**
- **response:** `Who will own the client Q&A, and can we have it by Friday?`
- **reusable_pattern:** `Who will own X, and can we have it by Y?`

---

## QB02-009 · Separate an observed result from its explanation

- **question_id:** `QB02-009`
- **scenario_id:** `SU-013`
- **stage:** `Speak Up`
- **question_type:** `Tone Check`
- **difficulty:** `2`
- **scenario_text:** 동료는 응답률이 5% 낮아진 것이 고객이 새 디자인을 싫어한다는 증거라고 말합니다. 확인된 사실은 응답률 변화뿐이고 원인은 아직 조사하지 않았습니다.
- **prompt:** 현재 evidence status를 가장 정확히 표현한 문장은 무엇일까요?

- **A.** The response rate is down 5%, which confirms that customers are reacting negatively to the new design.
- **B.** The response rate is down 5%, but we should treat the design as unrelated unless we find evidence otherwise.
- **C.** Response rate is down 5%. The design may be a factor, but we haven't confirmed the cause.

- **correct_option:** `C`
- **distractor_types:** `A = treats an interpretation as fact`; `B = asserts the opposite conclusion without evidence`
- **option_A_rationale:** observed 5% change를 design dislike라는 confirmed explanation으로 확대하는 `treats an interpretation as fact`다.
- **option_B_rationale:** 원인이 미확인이라는 상태를 design과 무관하다는 default conclusion으로 바꾸는 `asserts the opposite conclusion without evidence`다.
- **option_C_rationale:** 관찰된 수치와 가능한 explanation의 certainty를 다르게 표시한다.
- **option_A_target_customer_choice_reason:** 디자인 변경 직후 응답률이 떨어졌으므로 두 현상을 직접 연결하는 것이 자연스럽다고 느낄 수 있다.
- **option_B_target_customer_choice_reason:** design과의 연결 evidence가 아직 없으므로 반대 evidence가 나올 때까지 무관한 것으로 두는 편이 더 신중하다고 생각할 수 있다.
- **unique_answer_basis:** decisive fact = only the 5% response-rate decline is observed and no cause has been investigated; tested function = label an explanation as possible rather than confirmed without replacing it with an opposite claim.
- **answer_explanation:** C는 5% 하락을 fact로, design을 possible factor로 표시한다. `may`와 `haven't confirmed`가 observation과 interpretation의 강도를 분리한다.
- **key_expression:** `X may be a factor, but we haven't confirmed the cause.`
- **expression_note:** 가능한 explanation을 열어 두되 observed fact보다 강하게 말하지 않는 evidence frame이다.
- **reusable_pattern:** `What we know is X. Y may be a factor, but we haven't confirmed the cause.`
- **save_target:** `Y may be a factor, but we haven't confirmed the cause.`
- **tags:** `observation-vs-interpretation`, `evidence`, `meeting`, `peer`, `certainty`

### Answer screen

- **Correct / Incorrect:** 정답은 **C**입니다.
- **Why it works:** 확인된 것은 5% 하락뿐입니다. C는 design을 가능한 factor로 남기면서 cause confirmation을 넘어서지 않습니다.
- **Contrast:** A = interpretation as fact · B = opposite unsupported claim
- **Take this with you:** `The design may be a factor, but we haven't confirmed the cause.`
- **save_target:** `Y may be a factor, but we haven't confirmed the cause.`

### Review variant

- **review_scenario:** 배송 문의가 늘었지만 새 안내문이 원인인지는 조사하지 않았습니다. 동료는 안내문이 혼란을 만들었다고 단정합니다.
- **recall_prompt:** observation과 possible explanation을 구분해 보세요. **[정답 보기]**
- **response:** `What we know is that delivery questions increased. The new notice may be a factor, but we haven't confirmed the cause.`
- **reusable_pattern:** `What we know is X. Y may be a factor, but we haven't confirmed the cause.`

---

## QB02-010 · Disagree upward with the decisive evidence

- **question_id:** `QB02-010`
- **scenario_id:** `SU-015`
- **stage:** `Speak Up`
- **question_type:** `Best Response`
- **difficulty:** `3`
- **scenario_text:** 상사는 금요일 납품이 가능하다고 말하지만 공급업체는 월요일 이전에는 출고할 수 없다고 서면으로 확인했습니다. 회의에서는 오늘 고객에게 전달할 일정을 확정해야 합니다.
- **prompt:** 어떻게 이견을 제시하는 것이 가장 적절할까요?

- **A.** I'm slightly concerned Friday could be difficult; perhaps we should double-check the timing with the vendor.
- **B.** I don't think Friday is feasible. The vendor has confirmed in writing that dispatch can't happen before Monday.
- **C.** You're overlooking a clear written confirmation: the vendor cannot dispatch anything before Monday.

- **correct_option:** `B`
- **distractor_types:** `A = hedges a confirmed constraint`; `C = personalizes the evidence gap`
- **option_A_rationale:** 이미 확인된 Monday constraint를 `slightly concerned`와 재확인 제안으로 약화하는 `hedges a confirmed constraint`다.
- **option_B_rationale:** 사람의 판단을 평가하지 않고 Friday feasibility와 결정적 evidence를 직접 연결한다.
- **option_C_rationale:** 사실은 정확하지만 `You're overlooking`으로 evidence gap을 상사의 개인적 실수로 만들어 방어적 반응을 부를 수 있는 `personalizes the evidence gap`이다.
- **option_A_target_customer_choice_reason:** 상사에게 정면으로 반대하기보다 concern으로 시작하고 vendor에게 다시 확인하는 편이 안전하다고 느낄 수 있다.
- **option_C_target_customer_choice_reason:** 서면 근거가 명확하므로 누락된 사실을 강하게 지적해야 일정 오류를 막을 수 있다고 생각할 수 있다.
- **unique_answer_basis:** decisive fact = the vendor has already confirmed in writing that dispatch cannot occur before Monday and a client date must be set today; tested function = state an evidence-led disagreement directly without weakening the fact or turning it into personal blame.
- **answer_explanation:** B는 Friday를 불가능하게 만드는 written evidence를 직접 제시한다. C의 문제는 bluntness가 아니라 사람을 지적해 오늘의 일정 결정을 방어 공방으로 바꿀 수 있다는 점이다.
- **key_expression:** `I don't think X is feasible.`
- **expression_note:** hierarchy 앞에서도 확인된 constraint를 막연한 concern으로 낮추지 않는 evidence-led disagreement다.
- **reusable_pattern:** `I don't think X is feasible. Y has confirmed that Z.`
- **save_target:** `I don't think X is feasible.`
- **tags:** `upward-disagreement`, `evidence`, `deadline`, `meeting`, `directness-not-aggression`

### Answer screen

- **Correct / Incorrect:** 정답은 **B**입니다.
- **Why it works:** B는 확인된 Monday constraint를 약화하지 않고 Friday feasibility에 바로 연결합니다. 사람을 탓하지 않아 일정 결정에 집중할 수 있습니다.
- **Contrast:** A = weakens a hard fact · C = personalizes the correction
- **Take this with you:** `I don't think Friday is feasible. The vendor has confirmed...`
- **save_target:** `I don't think X is feasible.`

### Review variant

- **review_scenario:** 상사는 목요일 설치가 가능하다고 말하지만 현장팀은 금요일 전에는 접근할 수 없다고 서면으로 확인했습니다.
- **recall_prompt:** 확인된 근거로 직접 이견을 제시해 보세요. **[정답 보기]**
- **response:** `I don't think Thursday is feasible. The site team has confirmed that access won't be available before Friday.`
- **reusable_pattern:** `I don't think X is feasible. Y has confirmed that Z.`

---

## QB02-011 · Confirm what you heard before answering

- **question_id:** `QB02-011`
- **scenario_id:** `SU-024`
- **stage:** `Speak Up`
- **question_type:** `Choose the Follow-up`
- **prompt_scope:** `first question`
- **difficulty:** `1`
- **scenario_text:** 통화 음질이 좋지 않아 상대가 `regional version`과 `original version` 중 어느 파일을 요청했는지 확실하지 않습니다. 이 한 가지를 확인하면 바로 답할 수 있습니다.
- **prompt:** 가장 먼저 무엇을 묻는 것이 좋을까요?

- **A.** Just to make sure I heard you correctly, did you say the regional version or the original version?
- **B.** Could you repeat everything you just said about the file and what you need from us?
- **C.** I'll send the regional version now, unless you meant the original one instead.

- **correct_option:** `A`
- **distractor_types:** `B = requests unnecessary full repetition`; `C = acts on a hearing guess`
- **option_A_rationale:** 들리지 않은 한 지점을 두 실제 대안으로 paraphrase해 빠르게 확인한다.
- **option_B_rationale:** 필요한 ambiguity는 하나뿐인데 전체 설명을 다시 요구하는 `requests unnecessary full repetition`이다.
- **option_C_rationale:** 확인 전에 regional version을 default로 발송하는 `acts on a hearing guess`다.
- **option_B_target_customer_choice_reason:** 음질이 나빴다면 일부만 확인하기보다 전체 요청을 다시 듣는 편이 오류를 줄인다고 생각할 수 있다.
- **option_C_target_customer_choice_reason:** 빠르게 진행하면서 상대가 틀린 경우에만 고치도록 하는 것이 효율적이라고 느낄 수 있다.
- **unique_answer_basis:** decisive fact = only the regional-versus-original phrase was unclear; tested function = paraphrase the two heard alternatives in a narrow confirmation question before acting.
- **answer_explanation:** A는 통화 전체를 되돌리지 않고 들리지 않은 핵심만 확인한다. `did you say X or Y?`는 hearing problem을 actionable choice로 바꾼다.
- **key_expression:** `Just to make sure I heard you correctly...`
- **expression_note:** 음질 문제를 상대 탓으로 돌리지 않고 들은 두 대안을 확인하는 live phrase다.
- **reusable_pattern:** `Just to make sure I heard you correctly, did you say X or Y?`
- **save_target:** `Just to make sure I heard you correctly...`
- **tags:** `hearing-check`, `phone`, `global-colleague`, `clarification`, `first-question`

### Answer screen

- **Correct / Incorrect:** 정답은 **A**입니다.
- **Why it works:** 불확실한 부분은 두 version 중 하나뿐입니다. A는 그 지점만 paraphrase해 바로 확인합니다.
- **Contrast:** B = repeats too much · C = acts on a guess
- **Take this with you:** `Just to make sure I heard you correctly, did you say X or Y?`
- **save_target:** `Just to make sure I heard you correctly...`

### Review variant

- **review_scenario:** 통화에서 상대가 `annual plan`과 `manual plan` 중 어느 것을 말했는지 한 단어만 들리지 않았습니다.
- **recall_prompt:** 들은 두 가능성을 좁혀 확인해 보세요. **[정답 보기]**
- **response:** `Just to make sure I heard you correctly, did you say the annual plan or the manual plan?`
- **reusable_pattern:** `Just to make sure I heard you correctly, did you say X or Y?`

---

## QB02-012 · Ask for the criterion behind a preference

- **question_id:** `QB02-012`
- **scenario_id:** `SU-028`
- **stage:** `Speak Up`
- **question_type:** `Tone Check`
- **difficulty:** `2`
- **scenario_text:** 동료가 회의에서 옵션 B를 강하게 선호하지만 판단 이유는 말하지 않았습니다. 결정 전에 그 기준을 알면 두 option을 같은 기준으로 비교할 수 있습니다.
- **prompt:** 동료의 reasoning을 가장 효과적으로 끌어내는 문장은 무엇일까요?

- **A.** You've dismissed option A pretty quickly—so what's wrong with it?
- **B.** What makes B the stronger option for you?
- **C.** Is B your preference mainly because it will be faster to implement?

- **correct_option:** `B`
- **distractor_types:** `A = face-threatening challenge`; `C = leading rationale assumption`
- **option_A_rationale:** rationale를 묻지만 `dismissed`와 `what's wrong`으로 상대 판단을 공격해 방어적 설명을 유도하는 `face-threatening challenge`다.
- **option_B_rationale:** 지지를 추정하거나 평가하지 않고 B의 decision criterion을 열린 질문으로 요청한다.
- **option_C_rationale:** 이유를 듣기 전에 speed라는 criterion을 제시하는 `leading rationale assumption`이다.
- **option_A_target_customer_choice_reason:** 옵션 A가 충분히 검토되지 않았다고 느끼면 문제점을 직접 물어야 균형 있는 논의가 된다고 생각할 수 있다.
- **option_C_target_customer_choice_reason:** B의 가장 눈에 띄는 장점이 속도라면 구체적으로 확인하는 편이 효율적이라고 느낄 수 있다.
- **unique_answer_basis:** decisive fact = the colleague has stated a preference but no reason, and the team needs the criterion for comparison; tested function = elicit rationale without supplying it or turning the question into a personal challenge.
- **answer_explanation:** B는 direct한 질문이지만 공격적이지 않다. A의 문제는 짧거나 blunt해서가 아니라 상대 판단을 성급하다고 평가해 필요한 reasoning을 얻기 어렵게 만든다는 점이다.
- **key_expression:** `What makes X the stronger option for you?`
- **expression_note:** preference의 기준을 방어적이지 않게 끌어내는 rationale question이다.
- **reusable_pattern:** `What makes X the stronger option for you?`
- **save_target:** `What makes X the stronger option for you?`
- **tags:** `rationale`, `preference`, `meeting`, `peer`, `directness-not-aggression`

### Answer screen

- **Correct / Incorrect:** 정답은 **B**입니다.
- **Why it works:** B는 B를 지지하거나 반박하기 전에 동료의 criterion을 묻습니다. 답을 유도하거나 판단을 공격하지 않습니다.
- **Contrast:** A = invites defensiveness · C = assumes the reason
- **Take this with you:** `What makes B the stronger option for you?`
- **save_target:** `What makes X the stronger option for you?`

### Review variant

- **review_scenario:** 동료가 공급업체 Y를 선호한다고 했지만 비용, 속도, 품질 중 어떤 기준 때문인지는 말하지 않았습니다.
- **recall_prompt:** preference의 이유를 열린 질문으로 확인해 보세요. **[정답 보기]**
- **response:** `What makes vendor Y the stronger option for you?`
- **reusable_pattern:** `What makes X the stronger option for you?`

---

## QB02-013 · Narrow a live discussion to the time available

- **question_id:** `QB02-013`
- **scenario_id:** `SU-036`
- **stage:** `Speak Up`
- **question_type:** `Best Response`
- **difficulty:** `2`
- **scenario_text:** 파트너는 여섯 개 안건을 놓고 지금 45분 논의를 원하지만 20분 뒤 다른 고객 통화가 있어 이 통화에 실제 사용할 수 있는 시간은 15분입니다. 안건 중 두 개는 오늘 상대와 합의해야 하고, 나머지 네 개는 통화 후 자료를 확인하면 답할 수 있습니다.
- **prompt:** 통화에서 어떻게 답하는 것이 가장 적절할까요?

- **A.** I have 15 minutes, but let's start with all six items and see how far we get before my next call.
- **B.** I have 15 minutes, so let's cover the four factual items now and schedule another meeting for the two decisions.
- **C.** I have 15 minutes. Let's use it for the two decisions, and I'll send answers on the four factual items afterward.

- **correct_option:** `C`
- **distractor_types:** `A = leaves the live agenda unprioritized`; `B = uses live time for the wrong items and adds a meeting`
- **option_A_rationale:** 모든 안건을 시작해 오늘 필요한 두 decision을 끝내지 못할 수 있는 `leaves the live agenda unprioritized`다.
- **option_B_rationale:** 비동기로 답할 수 있는 factual items에 live time을 쓰고 decision을 새 회의로 미루는 `uses live time for the wrong items and adds a meeting`이다.
- **option_C_rationale:** 제한된 live time을 합의가 필요한 두 decision에 쓰고 비동기 처리 가능한 항목은 후속 답변으로 분리한다.
- **option_A_target_customer_choice_reason:** 파트너가 준비한 순서를 존중해 모든 안건을 조금씩이라도 시작하는 편이 협조적으로 보일 수 있다.
- **option_B_target_customer_choice_reason:** factual items부터 빠르게 없애고 중요한 decision은 충분한 시간을 다시 잡아 논의하는 편이 안전하다고 생각할 수 있다.
- **unique_answer_basis:** decisive fact = only 15 minutes are usable for this discussion, two items require agreement today, and four can be answered after checking records; tested function = reserve scarce live time for synchronous decisions and move answerable follow-ups to an asynchronous channel.
- **answer_explanation:** C는 15분의 live time을 오늘 합의가 필요한 두 decision에 쓴다. 나머지는 답변 가능한 follow-up으로 분리해 boundary가 단순 refusal로 끝나지 않는다.
- **key_expression:** `I have 15 minutes now.`
- **expression_note:** live request에서 available time을 먼저 정하고 그 안의 scope를 제시하는 boundary frame이다.
- **reusable_pattern:** `I have X minutes now. We can cover Y, then handle Z by email.`
- **save_target:** `I have X minutes now.`
- **tags:** `time-boundary`, `phone`, `external-partner`, `agenda`, `follow-up`

### Answer screen

- **Correct / Incorrect:** 정답은 **C**입니다.
- **Why it works:** C는 15분의 live time을 오늘 합의가 필요한 두 decision에 집중합니다. 자료 확인으로 답할 항목은 후속 메시지로 분리합니다.
- **Contrast:** A = no agenda priority · B = saves live time for the wrong work
- **Take this with you:** `I have 15 minutes now. We can cover X, then handle Y by email.`
- **save_target:** `I have X minutes now.`

### Review variant

- **review_scenario:** 다음 일정 전까지 10분이 남았고 핵심 decision 하나는 지금 가능하며 세부 질문은 메일로 답할 수 있습니다.
- **recall_prompt:** 시간과 live scope를 함께 제한해 보세요. **[정답 보기]**
- **response:** `I have 10 minutes now. We can make the key decision, then handle the detailed questions by email.`
- **reusable_pattern:** `I have X minutes now. We can cover Y, then handle Z by email.`

---

## QB02-014 · Redirect a live accusation to joint evidence review

- **question_id:** `QB02-014`
- **scenario_id:** `HI-003`
- **stage:** `Handle It`
- **question_type:** `Tone Check`
- **difficulty:** `3`
- **scenario_text:** 고객과의 화상 회의에서 고객은 오류가 우리 회사의 연동 때문에 생겼다고 주장합니다. 현재 양측 로그는 일부만 확보됐고 어느 쪽이 원인인지 판단할 수 없습니다. 전체 로그는 오늘 함께 비교할 수 있습니다.
- **prompt:** 고객의 주장에 회의에서 즉시 어떻게 답하는 것이 가장 적절할까요?

- **A.** We haven't confirmed a problem in our integration, so the cause is probably in your environment.
- **B.** That's one possibility, but the partial logs don't confirm the source yet. Let's compare the complete logs together today.
- **C.** You're right—our integration caused the issue. We'll take responsibility while both teams complete the log review.

- **correct_option:** `B`
- **distractor_types:** `A = premature blame`; `C = premature responsibility admission`
- **option_A_rationale:** 자기 팀 원인이 확인되지 않았다는 사실을 고객 환경이 원인일 가능성으로 바꾸는 `premature blame`이다.
- **option_B_rationale:** 고객의 hypothesis를 한 가능성으로만 인정하고, 현재 evidence limit를 밝힌 뒤 대화를 오늘의 joint log review로 전환한다.
- **option_C_rationale:** partial logs만 있는 상태에서 고객의 accusation을 사실로 받아들이고 incident responsibility를 먼저 인정하는 `premature responsibility admission`이다.
- **option_A_target_customer_choice_reason:** 고객이 먼저 우리 integration을 지목했으므로 반대 가능성을 제시해 accusation에 즉시 대응하고 investigation 범위를 넓히고 싶을 수 있다.
- **option_C_target_customer_choice_reason:** live client conflict를 낮추려면 고객의 설명을 우선 받아들이고 ownership을 보여 주는 편이 신뢰 회복에 좋다고 느낄 수 있다.
- **unique_answer_basis:** decisive fact = the client has accused the speaker's integration during a live call, but only partial logs exist and the complete logs can be compared together today; tested function = acknowledge the client's hypothesis without accepting it as fact or counter-blaming, then redirect the live exchange to joint evidence review.
- **answer_explanation:** B의 `That's one possibility`는 고객의 hypothesis를 무시하지 않지만 admission으로 바꾸지도 않는다. 이어서 partial-log limit와 오늘의 공동 비교를 제시해 accusation을 evidence-based next step으로 전환한다.
- **key_expression:** `That's one possibility, but...`
- **expression_note:** 상대의 causal hypothesis를 대화에서 인정하되 사실로 채택하지 않고 evidence limit를 이어 말하는 live-response frame이다.
- **reusable_pattern:** `That's one possibility, but X doesn't confirm Y yet. Let's review Z together.`
- **save_target:** `That's one possibility, but...`
- **tags:** `live-accusation`, `hypothesis`, `joint-evidence`, `client-video`, `no-counter-blame`

### Answer screen

- **Correct / Incorrect:** 정답은 **B**입니다.
- **Why it works:** B는 고객의 주장을 가능한 hypothesis로만 받아들이고 partial logs의 한계를 분명히 합니다. 이어서 대화를 오늘의 공동 log review로 전환합니다.
- **Contrast:** A = blames too early · C = admits responsibility too early
- **Take this with you:** `That's one possibility, but the partial logs don't confirm the source yet.`
- **save_target:** `That's one possibility, but...`

### Review variant

- **review_scenario:** live call에서 파트너가 “your API caused the mismatch”라고 단정합니다. 현재 sample records만 있고 complete records는 오늘 함께 확인할 수 있습니다.
- **recall_prompt:** accusation을 인정도 반박도 하지 않고 joint evidence review로 전환해 보세요. **[정답 보기]**
- **response:** `That's one possibility, but the sample records don't confirm the source yet. Let's compare the complete records together today.`
- **reusable_pattern:** `That's one possibility, but X doesn't confirm Y yet. Let's review Z together.`

---

## QB02-015 · Retract the wrong attachment clearly

- **question_id:** `QB02-015`
- **scenario_id:** `HI-010`
- **stage:** `Handle It`
- **question_type:** `Best Revision`
- **difficulty:** `1`
- **scenario_text:** 고객에게 잘못된 가격표를 보낸 사실을 발송 직후 확인했습니다. 고객은 아직 회신하지 않았고 올바른 파일은 준비돼 있습니다. 이전 메일은 다음과 같습니다.
- **source_utterance:** `Please see the price list attached.`
- **prompt:** correction message로 가장 적절하게 고친 것은 무엇일까요?

- **A.** Sorry, the attachment may contain some outdated pricing. I'll confirm which version to use shortly.
- **B.** We've updated the pricing since my last email. Please use the new attachment instead.
- **C.** Please disregard the previous attachment and use the corrected price list attached here.

- **correct_option:** `C`
- **distractor_types:** `A = leaves the authoritative file unresolved`; `B = falsely implies a pricing change`
- **option_A_rationale:** wrong file임을 알면서 `may`와 future confirmation으로 사용 중단을 확정하지 않는 `leaves the authoritative file unresolved`다.
- **option_B_rationale:** 원래 가격이 바뀐 것이 아니라 잘못된 파일을 보낸 상황을 pricing update로 표현하는 `falsely implies a pricing change`다.
- **option_C_rationale:** 이전 attachment를 명확히 철회하고 바로 사용할 replacement file을 지정한다.
- **option_A_target_customer_choice_reason:** 오류 범위를 다시 확인한 뒤 확정적으로 안내하는 편이 안전하다고 느낄 수 있다.
- **option_B_target_customer_choice_reason:** 자신의 파일 실수를 강조하지 않고 new attachment로 자연스럽게 교체하고 싶을 수 있다.
- **unique_answer_basis:** decisive fact = the previous attachment is wrong, the pricing itself did not change, and the correct file is ready; tested function = retract one document and name its authoritative replacement explicitly.
- **answer_explanation:** C는 고객이 해야 할 행동을 두 개의 동사 `disregard`와 `use`로 분명히 한다. 가격 변경처럼 보이게 하거나 확인을 미룰 이유가 없다.
- **key_expression:** `Please disregard the previous attachment.`
- **expression_note:** 잘못 보낸 파일의 사용을 중단시키고 replacement를 지정하는 concise correction phrase다.
- **reusable_pattern:** `Please disregard X and use Y attached here.`
- **save_target:** `Please disregard the previous attachment.`
- **tags:** `wrong-attachment`, `retraction`, `client-email`, `document-control`, `best-revision`

### Answer screen

- **Correct / Incorrect:** 정답은 **C**입니다.
- **Why it works:** C는 이전 파일을 사용하지 말라는 instruction과 올바른 replacement를 동시에 제공합니다.
- **Contrast:** A = no resolved replacement · B = implies prices changed
- **Take this with you:** `Please disregard the previous attachment and use the corrected file attached here.`
- **save_target:** `Please disregard the previous attachment.`

### Review variant

- **review_scenario:** 파트너에게 잘못된 일정표를 보냈고 올바른 파일을 바로 첨부할 수 있습니다. 일정 자체는 변경되지 않았습니다.
- **recall_prompt:** 이전 파일을 철회하고 replacement를 지정해 보세요. **[정답 보기]**
- **response:** `Please disregard the previous attachment and use the corrected schedule attached here.`
- **reusable_pattern:** `Please disregard X and use Y attached here.`

---

## QB02-016 · Present a confirmed budget overrun as a real choice

- **question_id:** `QB02-016`
- **scenario_id:** `HI-011`
- **stage:** `Handle It`
- **question_type:** `Best Response`
- **difficulty:** `3`
- **scenario_text:** 프로젝트가 승인 예산을 12% 초과할 것이 확정됐습니다. 아직 남은 범위의 작업은 시작되지 않았으며, 범위를 줄이면 초과 폭을 4%로 낮출 수 있습니다. 전체 범위를 유지하려면 추가 승인이 필요하고, 당신에게는 그 승인 권한이 없습니다. 남은 작업 계획을 확정하려면 이번 회의에서 방향을 정해야 합니다.
- **prompt:** 상사에게 어떻게 보고하는 것이 가장 적절할까요?

- **A.** We're projected to exceed the approved budget by 12%. We can reduce the remaining scope and bring that down to 4%, or seek approval to retain the full scope.
- **B.** We're projected to exceed the budget by 12%, but reducing scope could bring it to 4%. Let's monitor it before deciding whether approval is needed.
- **C.** We're projected to exceed the budget by 12%. I'll retain the full scope and secure the additional approval rather than reduce it to 4%.

- **correct_option:** `A`
- **distractor_types:** `B = postpones a required decision despite confirmed facts`; `C = commits to a path and approval outside authority`
- **option_A_rationale:** confirmed 12% impact와 두 feasible decision path를 정확한 authority 수준으로 제시한다.
- **option_B_rationale:** 12%와 4%를 모두 말하지만 이미 확정된 facts와 오늘의 decision point를 다시 monitoring으로 미루는 `postpones a required decision despite confirmed facts`다.
- **option_C_rationale:** 전체 범위 유지와 추가 승인을 자신이 확정하는 `commits to a path and approval outside authority`다.
- **option_B_target_customer_choice_reason:** 남은 작업을 시작하기 전까지 수치가 더 바뀔 수 있으므로 즉시 scope나 approval을 결정하지 않는 편이 신중하다고 생각할 수 있다.
- **option_C_target_customer_choice_reason:** 전체 scope가 중요하다면 승인 절차를 추진하는 것이 가장 현실적인 recovery라고 생각할 수 있다.
- **unique_answer_basis:** decisive fact = the 12% overrun and 4% reduced-scope outcome are confirmed, a direction is required now, and full scope needs approval the speaker cannot grant; tested function = frame both decision paths precisely without deferring the choice or committing beyond authority.
- **answer_explanation:** A는 같은 수치를 두 실제 decision path로 바꾼다. `seek approval to retain the full scope`는 결과를 약속하지 않으면서 authority boundary를 지킨다.
- **key_expression:** `We can X, or seek approval to Y.`
- **expression_note:** 자신의 authority 밖에 있는 선택을 guarantee하지 않고 decision option으로 제시한다.
- **reusable_pattern:** `We're projected to exceed X by Y. We can A, or seek approval to B.`
- **save_target:** `We can X, or seek approval to Y.`
- **tags:** `budget-overrun`, `options`, `upward-meeting`, `authority`, `bad-news`

### Answer screen

- **Correct / Incorrect:** 정답은 **A**입니다.
- **Why it works:** A는 12% impact와 두 decision path를 수치로 보여 줍니다. 추가 funding은 약속하지 않고 approval option으로 둡니다.
- **Contrast:** B = delays the required decision · C = assumes approval
- **Take this with you:** `We can reduce the scope, or seek approval to retain the full scope.`
- **save_target:** `We can X, or seek approval to Y.`

### Review variant

- **review_scenario:** 일정이 3주 늦어질 것이 확정됐습니다. 기능 하나를 빼면 1주로 줄일 수 있고 전체 기능을 유지하려면 고객의 일정 승인이 필요합니다.
- **recall_prompt:** confirmed impact와 두 decision path를 보고해 보세요. **[정답 보기]**
- **response:** `We're projected to miss the date by three weeks. We can remove one feature to limit the delay to one week, or seek approval to retain the full scope.`
- **reusable_pattern:** `We're projected to exceed X by Y. We can A, or seek approval to B.`

---

## QB02-017 · Enforce a failed quality gate directly

- **question_id:** `QB02-017`
- **scenario_id:** `HI-015`
- **stage:** `Handle It`
- **question_type:** `Best Response`
- **difficulty:** `1`
- **scenario_text:** 필수 테스트 두 개가 실패했지만 상사는 오늘 출시하자고 합니다. quality gate를 통과하지 않은 출시를 승인할 권한은 없고, 내일 재검사 후 다시 결정할 수 있습니다.
- **prompt:** 회의에서 어떻게 답하는 것이 가장 적절할까요?

- **A.** I'm concerned about launching with two failed tests. I'd prefer to retest tomorrow, but we can proceed today if the schedule requires it.
- **B.** We can launch today if we monitor closely and roll back if either failed test causes an issue.
- **C.** We can't release while the required tests are failing. We can retest tomorrow and make the launch decision then.

- **correct_option:** `C`
- **distractor_types:** `A = understates a mandatory gate`; `B = accepts risk outside authority`
- **option_A_rationale:** 내일 retest를 언급하지만 release가 불가능한 상태를 personal preference로 만들고 schedule에 따라 오늘 진행할 수 있다고 두는 `understates a mandatory gate`다.
- **option_B_rationale:** quality gate 예외를 승인할 권한이 없는데 monitoring으로 risk를 수용하는 `accepts risk outside authority`다.
- **option_C_rationale:** current release boundary를 직접 말하고 내일 재검사라는 next decision point를 제시한다.
- **option_A_target_customer_choice_reason:** 상사의 제안을 정면으로 거절하기보다 concern과 reconsideration request로 말하는 편이 적절하다고 느낄 수 있다.
- **option_B_target_customer_choice_reason:** rollback plan이 있으면 business schedule을 지키면서 technical risk를 관리할 수 있다고 생각할 수 있다.
- **unique_answer_basis:** decisive fact = two required tests failed and the speaker cannot authorize release before the gate passes; tested function = state a non-negotiable release boundary directly and provide the next valid decision point.
- **answer_explanation:** C의 `can't release`는 aggressive한 표현이 아니라 authority와 gate를 정확히 반영한다. 내일 retest가 있으므로 blanket refusal도 아니다.
- **key_expression:** `We can't release while...`
- **expression_note:** mandatory quality condition이 충족되지 않았을 때 preference가 아닌 hard boundary로 말한다.
- **reusable_pattern:** `We can't release while X remains unresolved. We can Y and make the decision then.`
- **save_target:** `We can't release while X remains unresolved.`
- **tags:** `quality-gate`, `launch`, `upward-meeting`, `hard-boundary`, `directness`

### Answer screen

- **Correct / Incorrect:** 정답은 **C**입니다.
- **Why it works:** test failure는 concern이 아니라 release gate입니다. C는 오늘 launch를 막고 내일의 valid decision point를 남깁니다.
- **Contrast:** A = treats a gate as preference · B = exceeds authority
- **Take this with you:** `We can't release while the required tests are failing.`
- **save_target:** `We can't release while X remains unresolved.`

### Review variant

- **review_scenario:** 보안 검사가 실패했고 예외 승인 권한이 없습니다. 수정 후 금요일에 재검사할 수 있습니다.
- **recall_prompt:** mandatory gate와 next decision point를 말해 보세요. **[정답 보기]**
- **response:** `We can't deploy while the security check is failing. We can retest Friday and make the deployment decision then.`
- **reusable_pattern:** `We can't release while X remains unresolved. We can Y and make the decision then.`

---

## QB02-018 · Accept justified criticism with a specific correction

- **question_id:** `QB02-018`
- **scenario_id:** `HI-024`
- **stage:** `Handle It`
- **question_type:** `Best Response`
- **difficulty:** `2`
- **scenario_text:** 상사가 위험 보고가 늦었다고 지적합니다. 당신은 위험을 하루 전에 알고도 해결될 것 같아 공유하지 않았고, 그 판단이 팀의 reporting threshold를 어긴 것이 맞습니다.
- **prompt:** 어떻게 답하는 것이 가장 적절할까요?

- **A.** I expected the issue to be resolved, so I didn't want to escalate a risk that might disappear.
- **B.** You're right—I should have flagged the risk when it reached the threshold. Going forward, I'll flag risks as soon as they reach that threshold.
- **C.** I apologize. This won't happen again, and I'll make sure every possible risk is reported immediately.

- **correct_option:** `B`
- **distractor_types:** `A = defensive justification`; `C = overbroad guarantee and corrective action`
- **option_A_rationale:** confirmed reporting lapse를 인정하지 않고 당시 prediction으로 설명하는 `defensive justification`이다.
- **option_B_rationale:** 잘못된 decision point를 정확히 인정하고 기존 threshold에 맞는 specific correction을 약속한다.
- **option_C_rationale:** 재발하지 않을 것을 보장하고 `every possible risk`까지 확대하는 `overbroad guarantee and corrective action`이다.
- **option_A_target_customer_choice_reason:** 당시에는 합리적인 판단 근거가 있었음을 설명해야 상사가 상황을 공정하게 이해한다고 생각할 수 있다.
- **option_C_target_customer_choice_reason:** 명백한 lapse에는 강한 사과와 전면적인 재발 방지 약속이 신뢰 회복에 필요하다고 느낄 수 있다.
- **unique_answer_basis:** decisive fact = the speaker knowingly missed an existing reporting threshold; tested function = accept justified criticism and name the exact future trigger without defending the past choice or making an absolute promise.
- **answer_explanation:** B는 `You're right`로 confirmed lapse를 인정하고 corrective action을 같은 threshold에 연결한다. 변명이나 impossible guarantee보다 재사용 가능한 reporting behavior가 남는다.
- **key_expression:** `I should have flagged X when it reached Y.`
- **expression_note:** 과거의 잘못된 decision point와 앞으로의 correction을 구체적으로 연결한다.
- **reusable_pattern:** `You're right—I should have [action] when [trigger]. Going forward, I'll [action] as soon as [trigger].`
- **save_target:** `I should have flagged X when it reached Y.`
- **tags:** `accountability`, `feedback`, `upward-meeting`, `corrective-action`, `admission-boundary`

### Answer screen

- **Correct / Incorrect:** 정답은 **B**입니다.
- **Why it works:** reporting lapse는 확인됐습니다. B는 그 사실을 인정하고 앞으로 사용할 exact trigger를 다시 세웁니다.
- **Contrast:** A = explains instead of owning · C = overpromises
- **Take this with you:** `I should have flagged the risk when it reached the reporting threshold.`
- **save_target:** `I should have flagged X when it reached Y.`

### Review variant

- **review_scenario:** 상사가 비용 증가를 늦게 보고했다고 지적합니다. 내부 기준을 넘었을 때 알고도 다음 회의까지 기다린 사실이 확인됐습니다.
- **recall_prompt:** lapse와 future trigger를 구체적으로 인정해 보세요. **[정답 보기]**
- **response:** `You're right—I should have reported the increase when it crossed the threshold. Going forward, I'll report increases as soon as they cross that threshold.`
- **reusable_pattern:** `You're right—I should have [action] when [trigger]. Going forward, I'll [action] as soon as [trigger].`

---

## QB02-019 · Escalate with impact and a specific resource ask

- **question_id:** `QB02-019`
- **scenario_id:** `HI-030`
- **stage:** `Handle It`
- **question_type:** `Best Revision`
- **difficulty:** `1`
- **scenario_text:** 생산 오류가 고객 주문 40건에 영향을 주고 있습니다. 현장팀만으로는 오늘 운송사 마감 전에 복구할 수 없습니다. 추가 인력 두 명을 지금 투입하면 오늘 출고가 가능하고, 관리자는 그 인력을 재배정할 수 있습니다. 현재 작성한 메시지는 다음과 같습니다.
- **source_utterance:** `Urgent: there's a production problem. Please help ASAP.`
- **prompt:** 이 escalation을 가장 적절하게 고친 것은 무엇일까요?

- **A.** A production error is affecting 40 orders. We need two additional people now to keep today's dispatch on schedule.
- **B.** A production error is affecting 40 orders. Please reassign two people now; that will guarantee today's dispatch.
- **C.** A production error is affecting 40 orders, but the field team will keep working toward today's carrier cutoff before we request extra people.

- **correct_option:** `A`
- **distractor_types:** `B = adds an unsupported delivery guarantee`; `C = delays escalation despite the known capacity gap`
- **option_A_rationale:** confirmed impact, 필요한 resource, 지금 결정해야 하는 이유를 concise escalation으로 구성한다.
- **option_B_rationale:** 필요한 재배정을 명확히 요청하지만 추가 인력으로 오늘 출고가 보장된다고 확대하는 `adds an unsupported delivery guarantee`다.
- **option_C_rationale:** 현장팀만으로 carrier cutoff를 맞출 수 없다는 사실에도 extra people 요청을 뒤로 미루는 `delays escalation despite the known capacity gap`이다.
- **option_B_target_customer_choice_reason:** 필요한 인력이 확보되면 출고 계획을 자신 있게 확정해 manager에게 분명한 outcome을 주는 편이 좋다고 생각할 수 있다.
- **option_C_target_customer_choice_reason:** 추가 인력을 요청하기 전에 현장팀이 가능한 데까지 복구를 시도하는 편이 책임감 있어 보일 수 있다.
- **unique_answer_basis:** decisive fact = 40 orders are affected, the current team cannot meet the carrier cutoff, and two reassigned people make today's dispatch possible without guaranteeing it; tested function = make a specific, time-bound resource ask without converting a feasible recovery path into a guarantee.
- **answer_explanation:** A는 `Urgent`라는 label 대신 manager가 바로 승인할 수 있는 facts와 ask를 준다. direct escalation의 가치는 강한 tone이 아니라 decision-ready information에 있다.
- **key_expression:** `We need X now to keep Y on schedule.`
- **expression_note:** impact와 resource ask를 한 문장으로 연결하는 concise escalation frame이다.
- **reusable_pattern:** `X is affecting Y. We need Z now to keep A on schedule.`
- **save_target:** `We need X now to keep Y on schedule.`
- **tags:** `escalation`, `resource-ask`, `messenger`, `production-impact`, `best-revision`

### Answer screen

- **Correct / Incorrect:** 정답은 **A**입니다.
- **Why it works:** A는 40 orders, two people, today's dispatch라는 decision inputs를 모두 제공합니다. manager가 바로 resource 결정을 내릴 수 있습니다.
- **Contrast:** B = guarantees the outcome · C = delays a needed escalation
- **Take this with you:** `We need two additional people now to keep today's dispatch on schedule.`
- **save_target:** `We need X now to keep Y on schedule.`

### Review variant

- **review_scenario:** 데이터 오류가 고객 보고서 12건에 영향을 줍니다. reviewer 한 명을 지금 추가하면 오후 마감을 지킬 수 있습니다.
- **recall_prompt:** impact와 specific ask로 escalation해 보세요. **[정답 보기]**
- **response:** `A data error is affecting 12 client reports. We need one additional reviewer now to keep the afternoon deadline on schedule.`
- **reusable_pattern:** `X is affecting Y. We need Z now to keep A on schedule.`

---

## QB02-020 · Acknowledge a conduct complaint without admitting the claim

- **question_id:** `QB02-020`
- **scenario_id:** `HI-036`
- **stage:** `Handle It`
- **question_type:** `Tone Check`
- **difficulty:** `2`
- **scenario_text:** 고객이 팀원이 통화에서 무례했다고 항의합니다. 아직 통화 기록을 듣지 못해 실제 발언은 확인되지 않았지만 오늘 오후 4시까지 검토하고 후속 조치를 알려줄 수 있습니다.
- **prompt:** complaint의 seriousness와 evidence status를 가장 정확히 표현한 문장은 무엇일까요?

- **A.** I'm sure there was a misunderstanding; that colleague is usually very professional with clients.
- **B.** I'm sorry our colleague was rude. We'll address the behavior with them today and update you.
- **C.** I understand why that interaction was concerning. I'll review the call and update you by 4 p.m. today.

- **correct_option:** `C`
- **distractor_types:** `A = dismisses the reported experience`; `B = admits unverified misconduct`
- **option_A_rationale:** 기록 확인 전 직원 평판을 근거로 고객의 reported experience를 낮추는 `dismisses the reported experience`다.
- **option_B_rationale:** 실제 발언이 미확인인데 rude behavior를 사실로 인정하고 조치를 약속하는 `admits unverified misconduct`다.
- **option_C_rationale:** 고객이 우려할 이유를 인정하면서 conduct fact는 review 후로 남기고 구체적인 update time을 준다.
- **option_A_target_customer_choice_reason:** 평소 행동을 알면 고객이 상황을 오해했을 가능성을 먼저 설명해 팀원을 보호하고 싶을 수 있다.
- **option_B_target_customer_choice_reason:** 고객 경험을 진지하게 받아들이려면 먼저 사과하고 즉시 내부 조치를 약속해야 한다고 느낄 수 있다.
- **unique_answer_basis:** decisive fact = the complaint is serious but the call has not yet been reviewed, and a verified update is possible by 4 p.m.; tested function = acknowledge concern without dismissing the experience or admitting unverified conduct.
- **answer_explanation:** C는 고객의 concern을 조건부 감정처럼 만들지 않으면서도 rude conduct를 confirmed fact로 인정하지 않는다. 오늘 4시라는 next step이 acknowledgment를 action으로 연결한다.
- **key_expression:** `I understand why that interaction was concerning.`
- **expression_note:** 상대 경험의 seriousness를 인정하되 아직 확인하지 않은 행동 사실까지 인정하지 않는 complaint response다.
- **reusable_pattern:** `I understand why X was concerning. I'll review Y and update you by Z.`
- **save_target:** `I understand why X was concerning.`
- **tags:** `conduct-complaint`, `acknowledgment`, `client-call`, `evidence-status`, `admission-boundary`

### Answer screen

- **Correct / Incorrect:** 정답은 **C**입니다.
- **Why it works:** C는 complaint를 dismiss하지 않고 검토와 update를 약속합니다. 확인 전 misconduct admission은 하지 않습니다.
- **Contrast:** A = dismisses the experience · B = admits an unverified claim
- **Take this with you:** `I understand why that interaction was concerning. I'll review the call and update you by 4.`
- **save_target:** `I understand why X was concerning.`

### Review variant

- **review_scenario:** 파트너가 직원의 이메일이 위협적이었다고 항의합니다. 아직 원문을 확인하지 않았지만 오늘 안에 검토할 수 있습니다.
- **recall_prompt:** concern을 인정하면서 conduct fact는 확인 후로 남겨 보세요. **[정답 보기]**
- **response:** `I understand why that message was concerning. I'll review the email and update you by the end of today.`
- **reusable_pattern:** `I understand why X was concerning. I'll review Y and update you by Z.`



