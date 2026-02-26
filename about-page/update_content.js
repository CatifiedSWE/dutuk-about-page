const fs = require('fs');

function escapeRegExp(string) {
    return string.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
}

function safeReplace(text, searchStr, replacementStr) {
    let escaped = escapeRegExp(searchStr);
    // Match any whitespace (newlines, spaces, tabs) interchangeably when multiple spaces are present in source
    escaped = escaped.replace(/\\\s+/g, '\\s+');
    escaped = escaped.replace(/ /g, '\\s+');  // Also convert single spaces to \s+ just in case IDE formatting mutated them

    const reg = new RegExp(escaped, 'g');
    const matches = text.match(reg);
    if (!matches) {
        console.log(`Warning: pattern not found! -> ${searchStr.substring(0, 40)}...`);
        return text;
    }
    console.log(`Success: Replaced ${matches.length} target(s). -> ${searchStr.substring(0, 30)}...`);
    return text.replace(reg, () => replacementStr);
}

const filePath = String.raw`e:\My Programming Projects\dutuk-about-page\about-page\index.html`;
let html = fs.readFileSync(filePath, 'utf8');

// 1. HERO Replacements
//html = safeReplace(html, 'Stage 01: The Vendor Reality', '<span class="w-2 h-2 rounded-full bg-green-500 animate-pulse"></span> Free during launch');
// Stage 01 was removed in previous versions apparently or isn't there in current file (I don't see it).

html = safeReplace(html, 'Struggling to get <br>\n                <span class="serif-italic text-dutuk-maroon">new orders?</span>', 'Grow Your Event <br>\n                Business with <span class="serif-italic text-dutuk-maroon">Dutuk</span>');
html = safeReplace(html, 'Most vendors wait for phone calls that never come. They rely on "WhatsApp Status" and referral luck.', 'Get real event bookings from customers in Chennai. No middlemen. No time waste. 🚀');
html = safeReplace(html, "They have the skill. They just don't have the stage.", '✨ Limited early vendor slots available');

const btnOld = `<a href="#coming-soon" onclick="return false;"
                    class="relative inline-flex items-center justify-center px-10 py-5 bg-white border border-dutuk-maroon text-dutuk-maroon rounded-full font-display font-bold text-lg shadow-ethereal transition-all duration-700 opacity-90 cursor-not-allowed">
                    <span class="coming-soon-badge">Coming Soon</span>
                    Download from Playstore
                </a>`;
const btnNew = `<a href="#register"
                    class="relative inline-flex items-center justify-center px-10 py-5 bg-white border border-dutuk-maroon text-dutuk-maroon rounded-full font-display font-bold text-lg shadow-ethereal transition-all duration-700 opacity-90 hover:scale-105 hover:shadow-luxury">
                    📋 Register as Vendor
                </a>`;
html = safeReplace(html, btnOld, btnNew);

// 2. CHAOS Replacements (What is Dutuk?)
// html = safeReplace(html, 'Stage 02: The Client Struggle', 'What is Dutuk?'); - not in current file
html = safeReplace(html, 'For the client, planning <br>\n                            is a <span class="serif-italic">mountain of stress.</span>', 'We connect event <br>\n                            <span class="serif-italic text-dutuk-maroon">vendors & clients.</span>');
html = safeReplace(html, "They don't know who to trust. They have no clear pricing. <br>", 'Customers enter their budget & event details. We match them with you. <br>');
html = safeReplace(html, 'They are exhausted before the event\n                                even begins.', 'You receive genuine leads & booking opportunities.');
html = safeReplace(html, 'Discover The\n                                Cure', 'Trust & Safety');

// 3. BUBBLES Replacements
html = safeReplace(html, 'Zero Pricing<br>Transparency', 'Genuine event<br>inquiries');
html = safeReplace(html, 'Biased Vendor<br>Referrals', 'Transparent<br>communication');
html = safeReplace(html, 'Who Can<br>Be Trusted?', 'Customer ratings<br>& reviews');
html = safeReplace(html, 'Unforeseen<br>Hidden Costs', 'Professional<br>platform support');
html = safeReplace(html, 'Last-Minute<br>Cancellations', 'Priority listing<br>for early vendors');
html = safeReplace(html, 'Communication<br>Fragmentation', 'No fee<br>initially');

// 4. BRIDGE Replacements (Earn More Bookings)
// html = safeReplace(html, 'Stage 03: The Bridge', 'Stage 03: The Process'); - not in current
html = safeReplace(html, 'We build the <span class="serif-italic text-dutuk-maroon">Bridge.</span>', 'Earn More <span class="serif-italic text-dutuk-maroon">Bookings.</span>');
html = safeReplace(html, 'Dutuk is the structural connection. We take the hidden talent and the desperate client and bring\n                    them to one single table.', 'Dutuk helps vendors get more visibility and consistent inquiries. ⭐ Early vendors get priority exposure.');

html = safeReplace(html, '>Verified Pricing<', '>More Leads<');
html = safeReplace(html, '>Direct Connection<', '>More Bookings<');
html = safeReplace(html, '>Total Structure<', '>More Income<');

// 5. HOW IT WORKS Replacements
html = safeReplace(html, 'Create your vendor profile in minutes. List your service packages and set your pricing.', 'Create your vendor profile in minutes.');
html = safeReplace(html, 'Receive Event Leads', 'Receive event leads');
html = safeReplace(html, 'Get genuine leads and inquiries from customers in Chennai who are actively planning events.', 'Get inquiries from customers near you.');
html = safeReplace(html, 'Confirm & Provide', 'Confirm & provide service');
html = safeReplace(html, 'Connect directly with the client, finalize the booking, and deliver your exceptional\n                            service.', 'Connect directly and finalize the booking.');
html = safeReplace(html, 'Get Paid & Grow', 'Get paid & grow');
html = safeReplace(html, 'Earn your fee, build your reputation with reviews, and watch your business visibility grow.', 'Earn, build reviews, and grow your reputation.');
html = safeReplace(html, 'Your path from <span class="serif-italic">hidden to booked.</span>', 'Four simple steps to start <br> <span class="serif-italic text-dutuk-maroon">growing your business.</span>');

// 6. ECOSYSTEM Replacements (Who can join)
html = safeReplace(html, 'Catering</span>', 'Catering Services</span>');
html = safeReplace(html, '>Decoration</span>', '>Decoration & Balloon Setup</span>');
html = safeReplace(html, '>Photography</span>', '>Photography & Videography</span>');
html = safeReplace(html, '>Entertainment</span>', '>DJs & Entertainment</span>');
html = safeReplace(html, '>Venues</span>', '>Venues & Party Halls</span>');

// Add 9th item to Ecosystem
const ecosystemItem = `<div
                    class="eco-card p-10 bg-dutuk-beige rounded-[2.5rem] border border-dutuk-maroon/5 flex flex-col items-center justify-center gap-6 eco-group hover:bg-dutuk-maroon transition-all duration-700">
                    <div
                        class="w-16 h-16 rounded-full bg-white flex items-center justify-center eco-group-hover:scale-110 transition-transform duration-500">
                        <svg width="32" height="32" viewBox="0 0 24 24" fill="none" stroke="#800000" stroke-width="1.5"
                            stroke-linecap="round" stroke-linejoin="round">
                            <circle cx="12" cy="12" r="1" />
                            <circle cx="19" cy="12" r="1" />
                            <circle cx="5" cy="12" r="1" />
                        </svg>
                    </div>
                    <span
                        class="text-xs uppercase font-bold tracking-[0.2em] eco-group-hover:text-white transition-colors">Others</span>
                </div>`;
const ecosystemReplaced = `<div
                    class="eco-card p-10 bg-dutuk-beige rounded-[2.5rem] border border-dutuk-maroon/5 flex flex-col items-center justify-center gap-6 eco-group hover:bg-dutuk-maroon transition-all duration-700">
                    <div
                        class="w-16 h-16 rounded-full bg-white flex items-center justify-center eco-group-hover:scale-110 transition-transform duration-500">
                        <svg width="32" height="32" viewBox="0 0 24 24" fill="none" stroke="#800000" stroke-width="1.5"
                            stroke-linecap="round" stroke-linejoin="round">
                            <path d="M4 19h16V5H4v14z" />
                            <path d="M8 22h8" />
                        </svg>
                    </div>
                    <span
                        class="text-[10px] text-center uppercase font-bold tracking-[0.2em] eco-group-hover:text-white transition-colors">Rental & Stage<br>Setup</span>
                </div>
                <div
                    class="eco-card p-10 bg-dutuk-beige rounded-[2.5rem] border border-dutuk-maroon/5 flex flex-col items-center justify-center gap-6 eco-group hover:bg-dutuk-maroon transition-all duration-700">
                    <div
                        class="w-16 h-16 rounded-full bg-white flex items-center justify-center eco-group-hover:scale-110 transition-transform duration-500">
                        <svg width="32" height="32" viewBox="0 0 24 24" fill="none" stroke="#800000" stroke-width="1.5"
                            stroke-linecap="round" stroke-linejoin="round">
                            <circle cx="12" cy="12" r="1" />
                            <circle cx="19" cy="12" r="1" />
                            <circle cx="5" cy="12" r="1" />
                        </svg>
                    </div>
                    <span
                        class="text-xs uppercase font-bold tracking-[0.2em] eco-group-hover:text-white transition-colors">Others</span>
                </div>`;
html = safeReplace(html, ecosystemItem, ecosystemReplaced);

// 7. ADVANTAGE Replacements (Why join)
html = safeReplace(html, 'Why vendors <span class="serif-italic text-dutuk-maroon">choose Dutuk.</span>', 'Why vendors <span class="serif-italic text-dutuk-maroon">join Dutuk.</span>');

html = safeReplace(html, '•</span> Irregular or seasonal bookings that slow\n                            your\n                            growth', '•</span> Irregular bookings');
html = safeReplace(html, '•</span> Heavy dependence on agents and expensive\n                            middlemen', '•</span> Depend on agents & middlemen');
html = safeReplace(html, '•</span> Constant price bargaining and exhaustion\n                            of time\n                            waste', '•</span> Price bargaining & time waste');
html = safeReplace(html, '•</span> Difficulty in reaching high-quality,\n                            verified\n                            customers', '•</span> Hard to find quality customers');

html = safeReplace(html, '•</span> Direct customer leads delivered straight to your\n                            dashboard', '•</span> Direct customer leads');
html = safeReplace(html, '•</span> Higher frequency of bookings consistently every month', '•</span> More bookings every month');
html = safeReplace(html, '•</span> Verified customer requests with clear budget\n                            expectations', '•</span> Verified customer requests');

const liOld = `<li class="flex items-start gap-4 text-white/80">
                            <span class="text-white mt-1">•</span> Build ultimate trust using authentic ratings &
                            reviews
                        </li>`;
const liNew = `<li class="flex items-start gap-4 text-white/80">
                            <span class="text-white mt-1">•</span> Build trust with ratings & reviews
                        </li>
                        <li class="flex items-start gap-4 text-white/80">
                            <span class="text-white mt-1">•</span> Grow your business visibility
                        </li>`;
html = safeReplace(html, liOld, liNew);

// 8. RESOLUTION Replacements (Final CTA)
html = safeReplace(html, 'Start getting more <br class="hidden md:block">\n                    <span class="serif-italic">event bookings today.</span>', 'Start getting more <br class="hidden md:block">\n                    <span class="serif-italic">bookings today.</span>');

const ctaOld = `<a href="#coming-soon" onclick="return false;"
                        class="group relative px-10 md:px-12 py-5 md:py-7 bg-dutuk-charcoal md:bg-white border border-transparent md:border-dutuk-charcoal/10 text-white md:text-dutuk-charcoal font-display font-medium text-lg md:text-xl rounded-full shadow-luxury md:shadow-ethereal hover:shadow-luxury hover:scale-105 transition-all duration-700 overflow-hidden w-full max-w-xs md:w-auto flex items-center justify-center gap-3 opacity-90 cursor-not-allowed">
                        <span
                            class="absolute top-2 right-4 px-2 py-0.5 bg-dutuk-maroon text-[7px] md:text-[8px] text-white rounded-full uppercase tracking-widest font-bold">Coming
                            Soon</span>
                        <svg width="22" height="22" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"
                            class="group-hover:scale-110 transition-transform duration-500">
                            <path
                                d="M3.24988 2.05005C3.08988 2.21005 2.99988 2.45005 2.99988 2.76005V21.25C2.99988 21.56 3.08988 21.8 3.24988 21.96L3.30988 22.01L13.1499 12.17V11.83L3.30988 1.99005L3.24988 2.05005Z"
                                fill="#2196F3" />
                            <path
                                d="M16.41 15.42L13.15 12.16V11.82L16.41 8.56006L16.46 8.59006L20.29 10.77C21.39 11.39 21.39 12.41 20.29 13.03L16.46 15.21L16.41 15.42Z"
                                fill="#FFC107" />
                            <path
                                d="M16.46 15.2L13.15 11.89L3.30981 21.73C3.65981 22.1 4.23981 22.14 4.88981 21.77L16.46 15.2Z"
                                fill="#F44336" />
                            <path
                                d="M16.46 8.59009L4.88981 2.02009C4.23981 1.65009 3.65981 1.69009 3.30981 2.06009L13.15 11.9L16.46 8.59009Z"
                                fill="#4CAF50" />
                        </svg>
                        <div class="text-left flex flex-col items-start pt-1">
                            <span class="text-[7px] md:text-[8px] uppercase tracking-widest leading-none opacity-40">Get
                                it on</span>
                            <span class="text-base md:text-lg">Google Play</span>
                        </div>
                    </a>`;

const ctaNew = `<a href="#register"
                        class="group relative px-10 md:px-12 py-5 md:py-7 bg-white md:bg-white border border-transparent md:border-dutuk-maroon/20 text-dutuk-charcoal md:text-dutuk-charcoal font-display font-medium text-lg md:text-xl rounded-full shadow-luxury md:shadow-ethereal hover:shadow-luxury hover:scale-105 transition-all duration-700 overflow-hidden w-full max-w-xs md:w-auto flex items-center justify-center gap-3">
                        <div class="text-left flex items-center justify-center">
                            <span class="text-lg md:text-xl font-bold">📋 Register Now</span>
                        </div>
                    </a>`;
html = safeReplace(html, ctaOld, ctaNew);

html = safeReplace(html, '📞 Call us: <a href="tel:+919445775756" class="text-dutuk-charcoal font-bold underline">+91 94457 75756</a>', '📞 Call us: <a href="tel:+919445775756" class="text-dutuk-charcoal font-bold underline">+91 94457 75756</a>'); // NOOP just in case

// Insert Phone Number above resolution CTA 
const resolutionTextOld = `<p class="hidden md:block italic">The system is ready. The bridge is built. All you have to do is
                        cross it.</p>
                </div>`;
const resolutionTextNew = `<p class="hidden md:block italic">The system is ready. The bridge is built. All you have to do is
                        cross it.</p>
                    <p class="font-bold pt-4 text-dutuk-maroon text-lg">📞 <a href="tel:+919445775756" class="underline">+91 94457 75756</a></p>
                </div>`;
html = safeReplace(html, resolutionTextOld, resolutionTextNew);

fs.writeFileSync(filePath, html, 'utf8');
console.log('Script completed.');
