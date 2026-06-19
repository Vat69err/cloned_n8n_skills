// ─────────────────────────────────────────────────────────────────────────────
// PROCESS & PREDICT — handles the actual merged output format
// Input: single item  { type, date, rows[] }  where rows contain mixed
//        fields from SalesByProduct + ConsolidatedRefilling combined.
// Also reads history from the Read History node for predictions.
// ─────────────────────────────────────────────────────────────────────────────

const CANON = {
  "5 Star Oreo": "Cadbury Five Star Oreo",
  "ACT II Nachoz Jalapeno Flavour": "ACT II Nachoz Jalapeno",
  "Aloo bhujia": "Haldiram Bhujia",
  "BRITANNIA TREAT RICH CREME CHOCO": "Britannia Treat Rich Creme Choco",
  "Bingo  Cheese Nachos Flavour": "Bingo Cheese Nachos",
  "Bingo Cream & Onion Potato Chips (Rs 30)": "Bingo Cream & Onion Chips",
  "Bingo tomato": "Bingo Tomato Chips",
  "Blueberry muffin": "Blueberry Muffin",
  "Bonn Bourbon": "Bonn Bourbon Biscuit",
  "Bouli Moon fills Choco": "Bauli Moonfi Rolls",
  "Bourbon Biscuit 35": "Bonn Bourbon Biscuit",
  "Britania burbon biscuits": "Bonn Bourbon Biscuit",
  "Britannia Treat Croissant Chocolate": "Britannia Treat Croissant Chocolate",
  "Britannia Winkin Cow Cold Coffee (Rs.40)": "Britannia Winkin Cow Cold Coffee",
  "Brown bread corn sandwich": "Brown Bread Corn Sandwich (Fresh)",
  "Brownie": "Brownie (Fresh)",
  "CADBURY FUSE": "Cadbury Fuse",
  "CAVINS COLD COFFEE": "Cavin's Cold Coffee 180ml",
  "CAVINS VANILLA MILKSHAKE": "Cavin's Milkshake Vanilla 170ml",
  "COCA COLA ORIG 300ML": "Coca Cola Original 300ml",
  "COKE SPRITE CAN": "Sprite Can 300ml",
  "Cadbury Dairy Milk Chocolate": "Cadbury Dairy Milk",
  "Cadbury Fuse ( RS.10 )": "Cadbury Fuse",
  "Cavins Belgian Chocolate": "Cavin's Belgian Chocolate Milkshake 180ml",
  "Cavins Belgian Chocolate 180ml": "Cavin's Belgian Chocolate Milkshake 180ml",
  "Cavins Chocolate Milkshake": "Cavin's Milkshake Chocolate 170ml",
  "Cavins Chocolate Milkshake 180ml": "Cavin's Milkshake Chocolate 170ml",
  "Cavins Rose Lassi": "Cavin's Rose Lassi 180ml",
  "Cavins Strawberry Milkshake": "Cavin's Milkshake Strawberry 170ml",
  "Chocochip Muffin": "Chocochip Muffin",
  "Chocochip brownie": "Chocochip Brownie (Fresh)",
  "Chocolate truffle pastry": "Chocolate Truffle Pastry",
  "Coca Cola Can": "Coca Cola Can 300ml",
  "Coca Cola Coke Can": "Coca Cola Can 300ml",
  "Coke Zero Rs 30": "Coke Zero 300ml",
  "Coke zero sugar": "Coke Zero Sugar 300ml",
  "Crax Natkhat Classic (Rs.25)": "Crax Natkhat Classic",
  "Crax Rings Chatpata (Rs.25)": "Crax Rings Chatpata",
  "Crax cheese balls": "Crax Cheese Balls",
  "Cremica Burbon": "Cremica Bourbon Biscuit",
  "Cup Noodles Veggi Manchow": "Nissin Cup Noodles Veggie Manchow",
  "Dairy milk fruit and nut 50": "Cadbury Dairy Milk Fruit & Nut",
  "Dark Fantasy  Choco Fills": "Sunfeast Dark Fantasy Choco Fills",
  "Dark Fantasy Sandwich Creme Choco": "Sunfeast Dark Fantasy Choco Creme",
  "Diet Coke": "Diet Coke 300ml",
  "Diet Coke Can 300ml": "Diet Coke 300ml",
  "Donut": "Donut (Fresh)",
  "Doritos Sweet Chilli Flavour": "Doritos Sweet Chilli",
  "Drink": null,
  "Dukes waffy chocolate": "Dukes Wafer Chocolate",
  "Fanta Can": "Fanta 300ml",
  "Fanta Rs30": "Fanta 300ml",
  "Fuse": "Cadbury Fuse",
  "Haldiram Bhujia ( Rs 20 )": "Haldiram Bhujia",
  "Haldiram Bhujiya": "Haldiram Bhujia",
  "Haldiram Snac Lite Fun Fries Desi Punch": "Haldiram Snac Lite Fun Fries Desi Punch",
  "Haldiram Taka Tak": "Haldiram Taka Tak",
  "Haldiram TakaTak  ( Rs.20 )": "Haldiram Taka Tak",
  "Haldirams Punjabi Tadka": "Haldiram Punjabi Tadka",
  "Happydent Wave (Rs 10)": "Happydent Wave Gum",
  "Hershey's chocolate milkshake": "Hershey's Chocolate Milkshake",
  "Hide & Seek Biscuits": "Parle Hide & Seek Chocochip 100g",
  "Hide and Seek": "Parle Hide & Seek Chocochip 100g",
  "Kit Kat duo": "Nestle Kit Kat",
  "Kitkat Share& Snap": "Nestle Kit Kat",
  "Kurkure": "Kurkure Original",
  "Kurkure Chilli Chataka": "Kurkure Chilli Chataka",
  "Kurkure Lehar Masala Munch": "Kurkure Lehar Masala Munch",
  "Kurkure Lehar Masala Munch (Rs 25)": "Kurkure Lehar Masala Munch",
  "Lahori zeera": "Lahori Zeera Drink 200ml",
  "Lays American Style Cream & Onion": "Lays Cream & Onion",
  "Lays Chilli Lemon": "Lays Chilli Lemon",
  "Lays Cream and Onion": "Lays Cream & Onion",
  "Lays Cream and Onion (MRP 25)": "Lays Cream & Onion",
  "Lays Magic Masala": "Lays Magic Masala",
  "Lays Spanish Tomato Tango": "Lays Spanish Tomato Tango",
  "Lays Wavy Cream and Onion": "Lays Wavy Cream and Onion",
  "Lays Wavy Magic Masala": "Lays Wavy Magic Masala",
  "Lays Wavy Magic Masala (Rs 20)": "Lays Wavy Magic Masala",
  "Lays West Indies Hot and Sweet Chilli": "Lays West Indies Hot & Sweet Chilli",
  "Lemon Limca Cold Drink Can": "Limca Lemon Lime Can 300ml",
  "MINUTE MAID PULPY ORANGE": "Minute Maid Pulpy Orange",
  "Mazza Pet Bottel": "Minute Maid Pulpy Orange",
  "Mcvities Hobnob chocochip cookie": "McVities Hobnob Chocochip Cookie",
  "Milky Mist Mango Lassi": "Milky Mist Mango Lassi",
  "Milky Mist Spiced Mutter Milk": "Milky Mist Spiced Butter Milk",
  "Milkybar": "Milkybar Moosha",
  "Milkybar Moosha": "Milkybar Moosha",
  "Milkybar Moosha (Rs 10)": "Milkybar Moosha",
  "Moms Basket Natto lite": "Mom's Basket Natto Lite",
  "Moms basket indian masala": "Mom's Basket Indian Masala",
  "Moms basket indo korean": "Mom's Basket Indo Korean",
  "Moonfils Croissant Vanilla Creme 45 g": "Bauli Moonfi Rolls",
  "Mother dairy badaam": "Mother Dairy Badam Shake",
  "Mother dairy pista": "Mother Dairy Pista Shake",
  "Munch Max Brownie": "Nestle Munch Max Brownie",
  "Munchitos Delicious": "Munchitos Delicious",
  "Munchitos Delicious (Rs 25)": "Munchitos Delicious",
  "NESTLE MUNCH NUTS  MAX": "Nestle Munch Nuts Max",
  "Nescafe Classic Latte": "Nescafe Classic Latte",
  "Nestle Kit Kat": "Nestle Kit Kat",
  "Nestle Kitkat": "Nestle Kit Kat",
  "Nestle Kitkat (Rs 20)": "Nestle Kit Kat",
  "Nestle Munch Max": "Nestle Munch Max",
  "OREO ORIGINAL CHOCOLATEY SANDWICH BISCUITS": "Oreo Original Sandwich Biscuit",
  "Oreo vanilla": "Oreo Vanilla Creme",
  "Paper Boat Lychee Juice": "Paper Boat Lychee Juice 150ml",
  "Pran Potata Cheese Flavoured Biscuits": "Pran Potata Cheese Flavour",
  "Pran Potata Cream and Onion": "Pran Potata Cream & Onion",
  "Pran Potata Spicy Biscuits": "Pran Potata Spicy Biscuits",
  "Pran Potata Spicy Biscuits (Rs 25)": "Pran Potata Spicy Biscuits",
  "Real Apple Juice": "Real Apple Juice 180ml",
  "Real Coconut Water": "Real Active Coconut Water 200ml",
  "Real Guava": "Real Guava Juice 180ml",
  "Real Guava Juice 180ml": "Real Guava Juice 180ml",
  "Real Juice Mango": "Real Mango Juice 180ml",
  "Real Litchi Juice": "Real Litchi Juice 180ml",
  "Real Litchi Juice 180ml": "Real Litchi Juice 180ml",
  "Real Mango Juice 180ml - 180 ml": "Real Mango Juice 180ml",
  "Real Mix Juice 200ml": "Real Mixed Fruit Juice 200ml",
  "Real Mixed Fruit": "Real Mixed Fruit Juice 200ml",
  "Real Orange Juice 20": "Real Orange Juice 180ml",
  "Real pineapple (₹20)": "Real Pineapple Juice 180ml",
  "SNICKERS Rs 45": "Snickers Bar",
  "Sandwich": "Brown Bread Corn Sandwich (Fresh)",
  "Snickers Snicker Snack": "Snickers Snack Bar 20g",
  "Snickerss": "Snickers Bar",
  "Storia Coconut Water": "Real Active Coconut Water 200ml",
  "Storia Coconut Water 200ml": "Real Active Coconut Water 200ml",
  "Sunfeast Dark Fantasy Bourbon (Rs.30)": "Sunfeast Dark Fantasy Bourbon",
  "Sunfeast Dark Fantasy Choco Creme": "Sunfeast Dark Fantasy Choco Creme",
  "Sunfeast Dark Fantasy Sandwich Creme Vanilla": "Sunfeast Dark Fantasy Sandwich Creme Vanilla",
  "Sunfeast Fantastik Fruit N Nut Chocolate": "Sunfeast Fantastik Fruit & Nut Chocolate",
  "Sunfeast Fantastik Roast Almond 34 g": "Sunfeast Fantastik Roast Almond 34g",
  "Too Yumm Karare Chilli Achari": "Too Yumm Karare Chilli Achari",
  "Too Yumm Karare Chilli Achari (Rs20)": "Too Yumm Karare Chilli Achari",
  "Too yumm veggie stix sour cream and onion chips": "Too Yumm Veggie Stix Sour Cream & Onion",
  "Treat rich creme strawberry": "Britannia Treat Rich Creme Strawberry",
  "Uncle Chips Spicy Treat": "Uncle Chips Spicy Treat",
  "Unibic Snappers Potato Crackers Indi Spice (MRP 25)": "Unibic Snappers Indi Spice",
  "Unibic Snappers Potato Cream n Onion": "Unibic Snappers Cream & Onion",
  "Verka Namkeen Lassi": "Verka Namkeen Lassi",
  "Verka Sweet Lassi": "Verka Sweet Lassi",
  "WINKIN Cow Bourbon Shake": "Winkin Cow Bourbon Shake",
  "Wicked Gud Korean Spicy": "Wicked Gud Korean Spicy",
  "Winkin cow Strawberry": "Winkin Cow Strawberry Shake",
  "Winkin cow Vanilla": "Winkin Cow Vanilla Shake",
  "Winkin cow chocolate": "Winkin Cow Chocolate Shake",
  "Winkin cow lassi": "Winkin Cow Lassi",
  "Wrigleys Orbit Mixed Fruit": "Wrigley's Orbit Mixed Fruit Gum",
  "Yoga Bar 10g Dark Chocolate & Cranberry Protein Bar": "Yogabar Dark Choc & Cranberry Protein Bar",
  "Yoga Bar Apricot Fig": "Yogabar Apricot Fig Protein Bar",
  "Yoga Bar Blue Berry Pie (Rs 50)": "Yogabar Blueberry Pie Bar",
  "Yogabar Chocolate Chunk Nut": "Yogabar Chocolate Chunk Nut",
  // Products from your files not in the original canon map
  "Badam milk pio": "Verka Pio Badam Milk",
  "Chocolate pio": "Verka Pio Chocolate Dairy Drink",
  "Pista pio bottle": "Verka Pio Pista Dairy Drink",
  "Strawberry pio bottle": "Verka Pio Strawberry Dairy Drink",
  "Butterscotch pio bottle": "Verka Pio Butterscotch Dairy Drink",
  "Mango lassi": "Mango Lassi",
  "Strawberry lassi Verka": "Verka Strawberry Lassi",
  "Verka chocolate milk": "Verka Pio Chocolate Dairy Drink",
};

function canon(name) {
  if (!name) return null;
  const t = String(name).trim();
  if (CANON.hasOwnProperty(t)) return CANON[t]; // null means excluded
  return t; // pass through unknown names unchanged
}

// ─── 1. Read merged input ────────────────────────────────────────────────────
// The Merge All node outputs one item with all source data combined.
// We detect row types by which fields are present.
const mergedItem = $input.first().json;
const dateStr = mergedItem.date;
const rows = mergedItem.rows || [];

// ─── 2. Read history from Google Sheets (for predictions) ───────────────────
let historyRows = [];
try {
  historyRows = $('Read History').all()
    .map(i => i.json)
    .filter(r => r.date && r.canonical_name && r.total_qty !== undefined);
} catch (_) {
  // First run or sheet empty — predictions will use today's data only
  historyRows = [];
}

// ─── 3. Separate rows by type ───────────────────────────────────────────────
// A row is a sales row when it has a non-zero Total Quantity.
// A row is a refilling row when it has a non-zero Quantity (qty_added).
// The first ~30 rows from this merge format contain BOTH sets of fields;
// later rows contain refilling fields only. We handle both.

const salesByProductId = {};   // product_id → aggregated sales row
const refillingEvents  = [];
const stockLatest      = {};   // canonical_name → max qty_after seen

for (const r of rows) {
  const pid      = String(r['Product ID'] || '').trim();
  const rawName  = String(r['Product Name'] || '').trim();
  const cname    = canon(rawName);
  if (!cname || !pid) continue;

  const totalQty    = Number(r['Total Quantity'])      || 0;
  const totalSales  = Number(r['Total Sales'])         || 0;
  const qtyAdded    = Number(r['Quantity'])            || 0;
  const qtyAfter    = Number(r['Quantity After Refill'])|| 0;

  // ── Sales data ──
  // Take the highest total_qty seen for each product (guards against
  // duplicate product rows appearing in the mixed merge output).
  if (totalQty > 0 || totalSales > 0) {
    const existing = salesByProductId[pid];
    if (!existing || totalQty > existing.total_qty) {
      salesByProductId[pid] = {
        date:           dateStr,
        product_id:     pid,
        canonical_name: cname,
        raw_name:       rawName,
        brand:          String(r['Brand Name'] || '').replace(/^-$/, '').trim(),
        category:       String(r['Category']   || '').trim(),
        price:          Number(r['Price'])      || 0,
        cashless_qty:   Number(r['Cashless Quantity']) || 0,
        total_qty:      totalQty,
        cashless_sales: Number(r['Cashless Sales'])    || 0,
        total_sales:    totalSales,
      };
    }
  }

  // ── Refilling data (only rows where something was actually added) ──
  if (qtyAdded > 0) {
    refillingEvents.push({
      date:           dateStr,
      product_id:     pid,
      canonical_name: cname,
      raw_name:       rawName,
      asset_code:     String(r['Asset Code']    || '').replace(/^-$/, '').trim(),
      refiller:       String(r['Refiller Name'] || '').trim(),
      prev_qty:       Number(r['Previous Quantity']) || 0,
      qty_added:      qtyAdded,
      qty_after:      qtyAfter,
      price:          Number(r['Price'])  || 0,
      amount:         Number(r['Amount']) || 0,
    });
  }

  // ── Track latest (highest) qty_after per canonical name for stock estimate ──
  if (qtyAfter > (stockLatest[cname] || 0)) {
    stockLatest[cname] = qtyAfter;
  }
}

// ─── 4. Build Daily Sales array (sorted by revenue desc) ───────────────────
const dailySales = Object.values(salesByProductId)
  .sort((a, b) => b.total_sales - a.total_sales);

// ─── 5. Machine Sales — not available in this merged format ─────────────────
// The MachineWiseSales branch data did not survive the combineAll merge.
// machineSales will be empty; fix the workflow's Merge node to use
// "combineByPosition" or separate the branches to recover this data.
const machineSales = [];

// ─── 6. Predictions ─────────────────────────────────────────────────────────
const predictions = dailySales.map(row => {
  const name = row.canonical_name;

  // Filter historical rows for this product, sorted oldest → newest
  const hist = historyRows
    .filter(h => h.canonical_name === name)
    .sort((a, b) => (a.date > b.date ? 1 : -1));

  const last7  = hist.slice(-7).map(h  => Number(h.total_qty) || 0);
  const last30 = hist.slice(-30).map(h => Number(h.total_qty) || 0);

  const avg = arr =>
    arr.length > 0 ? arr.reduce((s, v) => s + v, 0) / arr.length : null;

  const avg7  = avg(last7)  ?? row.total_qty;  // fall back to today if no history
  const avg30 = avg(last30) ?? row.total_qty;

  // Linear trend slope over last 7 days (rising or falling demand)
  let slope = 0;
  if (last7.length >= 3) {
    const n  = last7.length;
    const xm = (n - 1) / 2;
    const ym = avg7;
    let num = 0, den = 0;
    last7.forEach((y, x) => {
      num += (x - xm) * (y - ym);
      den += (x - xm) ** 2;
    });
    slope = den > 0 ? num / den : 0;
  }

  const predicted_qty     = Math.max(0, Math.round(avg7 + slope));
  const stock             = stockLatest[name] || 0;
  const days_to_stockout  = avg7 > 0 ? Math.floor(stock / avg7) : null;
  const reorder_alert     = (days_to_stockout !== null && days_to_stockout <= 2) ? 'YES' : 'No';

  return {
    date_run:                   dateStr,
    canonical_name:             name,
    brand:                      row.brand,
    category:                   row.category,
    price:                      row.price,
    today_qty:                  row.total_qty,
    today_sales:                row.total_sales,
    avg_qty_7d:                 Math.round(avg7  * 10) / 10,
    avg_qty_30d:                Math.round(avg30 * 10) / 10,
    trend_slope_7d:             Math.round(slope * 10) / 10,
    predicted_tomorrow_qty:     predicted_qty,
    predicted_tomorrow_revenue: predicted_qty * row.price,
    current_stock:              stock,
    days_to_stockout:           days_to_stockout !== null ? days_to_stockout : 'N/A',
    reorder_alert,
    history_days_available:     hist.length,
  };
}).sort((a, b) => b.today_sales - a.today_sales);

// ─── 7. Output ───────────────────────────────────────────────────────────────
return [{json: { dailySales, machineSales, refillingEvents, predictions }}];
