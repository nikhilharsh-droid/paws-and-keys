// Made-up facts, in the same shape as makeFacts(). Used only by /wording?sample=1, so the home model can be tried any day.
// Robin is short of the next lesson's goal, Alex practiced too little, and Jamie has nothing to change.
export const SAMPLE = {week:'sample', subject:'Paws & Keys weekly recap: sample', top:'Robin passed 2 lessons, Alex passed 1 and Jamie passed 3 last week.', kids:[
  {name:'Robin', advice:{type:'fastlesson', lessons:['Number Sentences']}, lines:[
    ['Lessons', '2 passed (Names, Big Sentences) and 1 tried (Number Sentences), on 4 days'], ['Speed', 'about 16 words a minute, up from 14'], ['Accuracy', '96%, up from 95%'],
    ['High point', 'passed Big Sentences at 17 words a minute after 3 earlier tries'], ['Tricky in games', 'the question mark'],
    ['Next lesson', 'Number Sentences again. Best so far is 14 words a minute, and it needs 16.'], ['What would help', 'Another go at Number Sentences, a little faster than last time.']]},
  {name:'Alex', advice:{type:'days', lessons:[]}, lines:[
    ['Lessons', '1 passed (Animals), on 2 days (4 the week before)'], ['Speed', "about 9 words a minute, the same as before. That's a rough guide, from only 2 tries"], ['Accuracy', 'about 94%, up from 93%'],
    ['High point', 'passed Animals at 10 words a minute'], ['Next lesson', 'Short Sentences'],
    ['What would help', 'One short lesson on most days. There was too little practice to say more.']]},
  {name:'Jamie', advice:{type:'same', lessons:[]}, lines:[
    ['Lessons', '3 passed (Tiny Stories, Big Stories, Speed Check), on 5 days'], ['Speed', 'about 22 words a minute, up from 21'], ['Accuracy', '97%, the same as before'],
    ['High point', 'set a new speed record of 26 words a minute in Speed Check and earned 2 gym badges'], ['Next lesson', 'Leaving Home'],
    ['What would help', 'Nothing to change. Keep the same pace.']]}],
  foot:'Speed and accuracy leave out replays of old lessons.'};
