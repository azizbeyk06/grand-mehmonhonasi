const form = document.getElementById("bookingForm");
const message = document.getElementById("formMessage");

const checkin = document.getElementById("checkin");
const checkout = document.getElementById("checkout");
const room = document.getElementById("room");
const guests = document.getElementById("guests");
const totalPrice = document.getElementById("totalPrice");


// Xona narxlari
const roomPrices = {
    standard: 350000,
    deluxe: 550000,
    suite: 750000
};


// Bugungi sana
function getToday() {
    const date = new Date();

    date.setMinutes(
        date.getMinutes() - date.getTimezoneOffset()
    );

    return date.toISOString().split("T")[0];
}

const today = getToday();

checkin.min = today;
checkout.min = today;


// Sanani to'g'ri hisoblash
function getDateWithoutTimezone(dateString) {
    const parts = dateString.split("-");

    return new Date(
        Number(parts[0]),
        Number(parts[1]) - 1,
        Number(parts[2])
    );
}


// UMUMIY SUMMANI HISOBLASH
function calculateTotal() {

    // Sana tanlanmagan bo'lsa
    if (!checkin.value || !checkout.value) {
        totalPrice.textContent = "Umumiy summa: 0 so'm";
        return;
    }


    // Sanalarni olish
    const startDate = getDateWithoutTimezone(checkin.value);
    const endDate = getDateWithoutTimezone(checkout.value);


    // Necha kecha
    const difference =
        endDate.getTime() - startDate.getTime();

    const nights =
        Math.round(difference / (1000 * 60 * 60 * 24));


    // Noto'g'ri sana
    if (nights <= 0) {
        totalPrice.textContent = "Umumiy summa: 0 so'm";
        return;
    }


    // Tanlangan xona narxi
    const pricePerNight = roomPrices[room.value];


    // Umumiy summa
    const guestCount = Number(guests.value);
const total = pricePerNight * nights * guestCount;


    // Ekranga chiqarish
    totalPrice.textContent =
        "Umumiy summa: " +
        total.toLocaleString("uz-UZ") +
        " so'm";
}


// XONA O'ZGARGANDA
room.addEventListener("change", function () {
    calculateTotal();
});


// KELISH SANASI O'ZGARGANDA
checkin.addEventListener("change", function () {

    checkout.min = checkin.value || today;

    if (
        checkout.value &&
        checkout.value <= checkin.value
    ) {
        checkout.value = "";
    }

    calculateTotal();
});


// KETISH SANASI O'ZGARGANDA
checkout.addEventListener("change", function () {
    calculateTotal();
});


// Mehmonlar soni o'zgarganda ham hisoblash
guests.addEventListener("input", function () {
    calculateTotal();
});


// BRON QILISH
form.addEventListener("submit", function (event) {

    event.preventDefault();

    const name =
        document.getElementById("name").value.trim();

    const phone =
        document.getElementById("phone").value.trim();

    const guestNumber =
        Number(guests.value);


    if (!name || !phone) {
    message.style.color = "red";
    message.textContent =
        "Iltimos, ism va telefon raqamini kiriting.";

    return;
}

// TELEFON RAQAMINI TEKSHIRISH
const phonePattern = /^\+?998\d{9}$/;
const cleanPhone = phone.replace(/[\s()-]/g, "");

if (!phonePattern.test(cleanPhone)) {
    message.style.color = "red";
    message.textContent =
        "Telefon raqamini to'g'ri kiriting. Masalan: +998901234567";

    return;
}
    }


    if (
        !checkin.value ||
        !checkout.value ||
        checkout.value <= checkin.value
    ) {
        message.textContent =
            "Kelish va ketish sanalarini to'g'ri tanlang.";

        return;
    }


    if (
        !Number.isInteger(guestNumber) ||
        guestNumber < 1 ||
        guestNumber > 10
    ) {
        message.textContent =
            "Mehmonlar soni 1 dan 10 gacha bo'lishi kerak.";

        return;
    }


    calculateTotal();
    // BRON MA'LUMOTLARINI SAQLASH
const startDate = getDateWithoutTimezone(checkin.value);
const endDate = getDateWithoutTimezone(checkout.value);

const nights = Math.round(
    (endDate - startDate) / (1000 * 60 * 60 * 24)
);

const total = roomPrices[room.value] * nights * guestNumber;

const booking = {
    name: name,
    phone: phone,
    room: room.value,
    checkin: checkin.value,
    checkout: checkout.value,
    guests: guestNumber,
    total: total
};

const bookings = JSON.parse(
    localStorage.getItem("grandHotelBookings") || "[]"
);

bookings.push(booking);

localStorage.setItem(
    "grandHotelBookings",
    JSON.stringify(bookings)
);
    renderBookings();


    message.style.color = "#246b45";

    message.textContent =
        "Rahmat, " + name +
        "! Arizangiz yuborildi.";
});


// Sayt ochilganda hisoblash
calculateTotal();
// BRONLARNI SAYTDA KO'RSATISH
function renderBookings() {
    const bookingsList = document.getElementById("bookingsList");

    const bookings = JSON.parse(
        localStorage.getItem("grandHotelBookings") || "[]"
    );

    bookingsList.innerHTML = "";

    if (bookings.length === 0) {
        bookingsList.textContent = "Hozircha bronlar mavjud emas.";
        return;
    }

    bookings.forEach(function (booking, index) {
        const card = document.createElement("div");
        card.className = "card shadow-sm p-3 mb-3";

        const title = document.createElement("h5");
        title.textContent = booking.name;

        const details = document.createElement("p");
        details.textContent =
            "Telefon: " + booking.phone +
            " | Xona: " + booking.room +
            " | Kelish: " + booking.checkin +
            " | Ketish: " + booking.checkout +
            " | Mehmonlar: " + booking.guests +
            " | Jami: " + Number(booking.total).toLocaleString("uz-UZ") +
            " so'm";

        const deleteButton = document.createElement("button");
        deleteButton.textContent = "Bronni o'chirish";
        deleteButton.className = "btn btn-danger btn-sm";

        deleteButton.addEventListener("click", function () {
            const updatedBookings = JSON.parse(
                localStorage.getItem("grandHotelBookings") || "[]"
            );

            updatedBookings.splice(index, 1);

            localStorage.setItem(
                "grandHotelBookings",
                JSON.stringify(updatedBookings)
            );

            renderBookings();
        });

        card.appendChild(title);
        card.appendChild(details);
        card.appendChild(deleteButton);

        bookingsList.appendChild(card);
    });
}


// SAYT OCHILGANDA BRONLARNI CHIQARISH
renderBookings();
