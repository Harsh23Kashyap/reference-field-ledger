export function compare(data,a,b,scenario='full'){
 if(a===b)throw Error('Choose two different models.');
 const scenarioData=data.scenarios[scenario];if(!scenarioData||!scenarioData[a]||!scenarioData[b])throw Error('Unknown model or reference field.');
 const gaps=Object.entries(data.scenarios).map(([field,models])=>({field,gap:models[a].score-models[b].score}));
 const cats=Object.keys(scenarioData[a].categories).filter(c=>scenarioData[b].categories[c]);
 return {a,b,scenario,scoreA:scenarioData[a].score,scoreB:scenarioData[b].score,gap:scenarioData[a].score-scenarioData[b].score,gaps,min:Math.min(...gaps.map(x=>x.gap)),max:Math.max(...gaps.map(x=>x.gap)),categories:cats.map(c=>({category:c,gap:scenarioData[a].categories[c].score-scenarioData[b].categories[c].score})).sort((x,y)=>Math.abs(y.gap)-Math.abs(x.gap)||x.category.localeCompare(y.category))};
}
