import {readFileSync} from 'node:fs';
import {assess} from './assessment.mjs';
const file=process.argv[2];if(!file){console.error('Usage: node engine/run.mjs fixtures/saas-business.json');process.exit(1)}
try{console.log(JSON.stringify(assess(JSON.parse(readFileSync(file,'utf8'))),null,2));}catch(e){console.error(e.message);process.exit(1)}
