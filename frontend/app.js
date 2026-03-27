
// Получить Telegram WebApp
const tg = window.Telegram.WebApp;

function loadFlats(){
 let city = document.getElementById('city').value;
 let list = document.getElementById('list');
 list.innerHTML = "⏳ Загрузка квартир в городе " + city + "...";

 // Имитация загрузки (позже будет реальное API)
 setTimeout(()=>{
   // Пример данных - позже придут от бота
   const mockFlats = {
     'Москва': [
       { id: 1, title: '🔥 Студия в центре', price: 30000, district: 'Центр' },
       { id: 2, title: '⚡ 2-комн в эконом', price: 22000, district: 'Строгино' }
     ],
     'Екатеринбург': [
       { id: 3, title: '💎 Люкс апартаменты', price: 25000, district: 'Центр' }
     ],
     'Казань': [
       { id: 4, title: '🏡 Уютная 1-комн', price: 18000, district: 'Приокский' }
     ]
   };

   let flats = mockFlats[city] || [];
   
   if(flats.length === 0) {
     list.innerHTML = "❌ Квартир в городе " + city + " не найдено";
     return;
   }

   let html = '';
   flats.forEach(flat => {
     html += `
     <div class="card">
       ${flat.title}<br>
       📍 ${flat.district}<br>
       💰 ${flat.price}₽<br>
       <button onclick="book(${flat.id})">Забронировать</button>
     </div>
     `;
   });
   list.innerHTML = html;
 }, 800);
}

function book(flatId){
 alert("✅ Бронь активна 15 минут!\n\nКвартира #" + flatId + " зарезервирована.\nВы получите уведомление в Telegram");
 
 // Отправить данные боту (позже)
 if(tg && tg.sendData) {
   tg.sendData(JSON.stringify({action: 'book', flat_id: flatId}));
 }
}
