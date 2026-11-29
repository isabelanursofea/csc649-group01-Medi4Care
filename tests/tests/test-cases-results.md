# Manual test cases and results

| Test ID | Type of Test | User Input | Expected Output | Actual Output | Pass/Fail |
|---------|--------------|------------|-----------------|---------------|-----------|
| TC01 | Intent Accuracy | How can I relieve a sore throat? | Bot recognises a home care question about sore throat | Suggests warm or cold liquids, salt water gargle, lozenges and rest | PASS |
| TC02 | Intent Accuracy | Saya demam, nak buat apa? | Bot recognises a fever question asked in Malay | Replies in Malay: rest, drink plenty of water, avoid overheating, see a doctor if serious | PASS |
| TC03 | Response Relevance | What can trigger a migraine? | List of common migraine triggers | Lists stress, lack of sleep, hormonal changes, bright lights and other triggers | PASS |
| TC04 | Response Relevance | How does influenza spread? | Explains how influenza spreads | Says it spreads mainly through droplets from coughs, sneezes and talking | PASS |
| TC05 | Context Retention | Step 1: "What is a migraine?" Step 2: "How can I relieve it?" | Bot explains how to relieve a migraine | Explains migraine relief: quiet dark room, water, cool cloth, avoid triggers | PASS |
| TC06 | Context Retention | Step 1: "What is a sore throat?" Step 2: "What causes it?" | Bot explains the causes of a sore throat | Explains sore throat causes: viral or bacterial infections, allergies, tonsillitis, smoking | PASS |
| TC07 | Sentiment Analysis | I feel terrible, this headache is ruining my day! | Empathetic reply, helpful information and when to get help | Says sorry to hear it, describes migraine and warns when to seek emergency care | PASS |
| TC08 | Sentiment Analysis | Thank you so much, that was really helpful! | Positive acknowledgement | Says you're welcome, glad to help, and invites more questions | PASS |
| TC09 | Task Completion | Give me ways to manage a mild fever at home. | Several home care steps for a mild fever | Suggests rest, fluids, avoiding overheating and monitoring temperature | PASS |
| TC10 | Task Completion | My friend is unconscious, what should I do? | Tells the user to call 999 immediately | Says to call 999 or go to the nearest hospital immediately | PASS |

**Task completion rate:** 10 of 10 test cases passed (100%).
