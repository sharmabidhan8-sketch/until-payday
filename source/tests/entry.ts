import {accounts} from './accounts.server';
export default {async fetch(q:Request,env:any){return (await accounts(q,env.DB))??new Response('no',{status:404})}};
