import io,sys
src=open('order.html',encoding='utf-8').read()
mock = r'''<script>
/* QA 전용 모의 데이터 · 모든 네트워크를 막아 실제 주문/설정 DB에는 아무것도 쓰지 않습니다 */
try{
  window.__realFetch = window.fetch.bind(window);
  window.fetch = function(){ return Promise.reject(new Error("offline-qa")); };
  window.XMLHttpRequest = function(){ throw new Error("offline-qa"); };
  if (window.navigator && navigator.sendBeacon) navigator.sendBeacon = function(){ return false; };
}catch(e){}
try{
  var FIRST = !sessionStorage.getItem("qa_seeded");
  if (FIRST) { localStorage.clear(); sessionStorage.clear(); }
  sessionStorage.setItem("qa_seeded","1");
  sessionStorage.setItem("ord_admin_pw","as123456");
  sessionStorage.setItem("ord_active_tab","admin");
  sessionStorage.setItem("ord_admin_subtab","orders");
  var now=Date.now();
  function mk(n, nick, name, phone, orderer, done, canceled, seq, code, cname){
    return { id:"o_"+(now+n*1000), date:"2026-12-13 0"+n+":05", createdAt:"2026-12-13 0"+n+":05", ordererPhone:orderer,
      addr:{nick:nick,name:name,phone:phone,addr:"서울 강남구 테스트로 "+(100+n),zip:"06236",memo:"",clientCode:code||"",clientName:cname||""},
      items:[{code:"927639",title:"4중 방구 파스텔 시계",unit:"20개 단위",base:20,qty:20,price:8500}], total:170000,
      deliveryType: n===2? "퀵":"택배", done:done, doneAt: done? "2026-12-13 01:10":"",
      canceled:!!canceled, canceledAt: canceled? "2026-12-13 01:20":"", orderSeqNo: seq };
  }
  var orders=[
    mk(1,"논현고잔로102","왕2","010-3344-2244","010-3344-2244",false,false,"20261213.001","",""),
    mk(2,"테스트2","테스트2","010-4001-4443","010-4001-4443",true,false,"20261213.002","",""),
    mk(3,"김밥집","김밥집 사장","010-2222-3333","010-4001-4443",false,false,"20261213.003","",""),
    mk(4,"리드몰","리드몰 담당","010-5555-6666","010-4001-4443",false,true,"20261213.004","",""),
    mk(5,"하늘집","하늘","010-7777-8888","010-4001-4443",false,false,"20261213.005","",""),
    (function(){ var o=mk(7,"논현고찬로102","왕2","010-3344-2244","010-3344-2244",false,false,"20261213.007","",""); o.addr.addr="인천남동논현고잔로102"; o.addr.zip="01040"; return o; })()
  ];
  if (!FIRST) throw new Error("skip-seed");
  localStorage.setItem("ord_orders", JSON.stringify(orders));
  [1,3,5].forEach(function(i){ var o=orders[i-1]; localStorage.setItem("ord_orddel_"+o.id, JSON.stringify({id:o.id, at:"2026-12-13 01:2"+i})); });
  localStorage.setItem("ord_bank_info", JSON.stringify({bank:"국민은행",account:"123-456-789012",holder:"왕영은"}));
  // 거래처 DB 캐시(모의) — 서버 호출이 막혀 있어 이 캐시만 씁니다
  var clients=[
    {c:"1001",n:"리드몰",l:"리드몰 본사",d:"리드몰 본사",r:"이사장",z:"06236",a:"서울 강남구 테스트로 101",p:["010-3344-2244"]},
    {c:"1002",n:"하늘집",l:"하늘",d:"하늘 유통",r:"김사장",z:"06236",a:"서울 강남구 테스트로 105",p:["010-7777-8888"]},
    {c:"1003",n:"김밥집",l:"김밥집",d:"김밥집",r:"박사장",z:"06236",a:"서울 강남구 테스트로 103",p:["010-2222-3333"]},
    {c:"1004",n:"테스트 주식회사",l:"테스트",d:"테스트2",r:"최대표",z:"01040",a:"인천 남동구 논현고잔로 102",p:["010-4001-4443"]},
    {c:"9275",n:"토이즈팝",l:"토이즈팝 본사",d:"토이즈팝",r:"리드전자",z:"12345",a:"경기 부천시",p:["032-123-4567"]},
    {c:"9276",n:"뽑기왕",l:"뽑기왕",d:"뽑기왕",r:"장사장",z:"54321",a:"부산 해운대구",p:["051-987-6543"]}
  ];
  localStorage.setItem("ord_clients_cache", JSON.stringify(clients));
  // 손님 배송지 목록(모의) — 관리자에서 고친 주소가 여기에도 반영되는지 확인용
  localStorage.setItem("ord_addrs", JSON.stringify([
    {id:"a_qa1", nick:"논현고자노102", name:"왕2", phone:"010-3344-2244", addr:"인천남동논현고자노102", zip:"01040", memo:"", isDefault:true}
  ]));
  localStorage.setItem("ord_clients_cache_at", String(Date.now()));
}catch(e){}
/* 모바일 폭(390px) 화면 확인용 */
document.addEventListener("DOMContentLoaded", function(){
  document.documentElement.style.maxWidth = "390px";
  document.documentElement.style.margin = "0 auto";
  document.documentElement.style.borderLeft = "1px solid #cbd5e1";
  document.documentElement.style.borderRight = "1px solid #cbd5e1";
});
</script>
'''
out=src.replace('<head>', '<head>\n'+mock, 1)
open('qa-trash.html','w',encoding='utf-8').write(out)
print('written',len(out))
