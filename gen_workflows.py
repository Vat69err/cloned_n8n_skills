import json

SPREADSHEET_ID = "SPREADSHEET_ID_HERE"
GDRIVE_CRED = "googleDriveOAuth2Api"
GSHEETS_CRED = "googleSheetsOAuth2Api"

CANON_MAP = {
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
  "Drink": None,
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
  "Badam milk pio": "Verka Pio Badam Milk",
  "Chocolate pio": "Verka Pio Chocolate Dairy Drink",
  "Pista pio bottle": "Verka Pio Pista Dairy Drink",
  "Strawberry pio bottle": "Verka Pio Strawberry Dairy Drink",
  "Butterscotch pio bottle": "Verka Pio Butterscotch Dairy Drink",
  "Mango lassi": "Mango Lassi",
  "Strawberry lassi Verka": "Verka Strawberry Lassi",
  "Verka chocolate milk": "Verka Pio Chocolate Dairy Drink",
}

canon_js_lines = ["const CANON = {"]
for k, v in CANON_MAP.items():
    if v is None:
        canon_js_lines.append(f'  {json.dumps(k)}: null,')
    else:
        canon_js_lines.append(f'  {json.dumps(k)}: {json.dumps(v)},')
canon_js_lines.append("};")
CANON_JS = "\n".join(canon_js_lines)

# -------------------------------------------------------
# CODE: SET DATE
# -------------------------------------------------------
SET_DATE_CODE = r"""
const now = new Date();
// IST = UTC+5:30
const ist = new Date(now.getTime() + 5.5 * 60 * 60 * 1000);
const y = ist.getUTCFullYear();
const m = String(ist.getUTCMonth() + 1).padStart(2, '0');
const d = String(ist.getUTCDate()).padStart(2, '0');
const dateStr = `${y}-${m}-${d}`;

return [{json: {
  dateStr,
  salesFile: `vNetra_SalesByProduct_${dateStr}.xlsx`,
  refillingFile: `vNetra_ConsolidatedRefilling_${dateStr}.xlsx`,
  machineFile: `vNetra_MachineWiseSales_${dateStr}.xlsx`,
}}];
"""

# -------------------------------------------------------
# CODE: AGG SALES
# -------------------------------------------------------
AGG_SALES_CODE = r"""
const rows = $input.all()
  .map(i => i.json)
  .filter(r => r['Product Name'] && r['Product Name'] !== 'Product Name');
const dateStr = $('Set Date').first().json.dateStr;
return [{json: {type: 'sales', date: dateStr, rows}}];
"""

# -------------------------------------------------------
# CODE: AGG REFILLING
# -------------------------------------------------------
AGG_REFILLING_CODE = r"""
const rows = $input.all()
  .map(i => i.json)
  .filter(r => r['Product Name'] && r['Product Name'] !== 'Product Name');
const dateStr = $('Set Date').first().json.dateStr;
return [{json: {type: 'refilling', date: dateStr, rows}}];
"""

# -------------------------------------------------------
# CODE: AGG MACHINE (no-header xlsx, multi-section)
# -------------------------------------------------------
AGG_MACHINE_CODE = r"""
const allItems = $input.all();
const dateStr = $('Set Date').first().json.dateStr;
let currentMachine = '';
const machineRows = [];
const COL = ['Product ID','Product Code','Product Name','Brand Name','Category','HSN Code','Price',
             'Cash Quantity','Cashless Quantity','Total Quantity','Cash Sales','Cashless Sales','Total Sales'];

for (const item of allItems) {
  const raw = item.json;
  // Keys are 0,1,2,... when SpreadsheetFile headerRow=false
  const col0 = String(raw[0] || raw['0'] || '');
  if (col0.includes('Machine:')) {
    const m = col0.match(/Machine:\s*([^\n]+)/);
    currentMachine = m ? m[1].trim() : col0.split('\n')[1] || col0;
  } else if (col0 === 'Product ID' || col0 === 'Product Code') {
    // column header row – skip
  } else if (col0 && col0.length > 5 && currentMachine) {
    const row = {};
    COL.forEach((c, i) => { row[c] = raw[i] !== undefined ? raw[i] : raw[String(i)]; });
    if (row['Product Name']) machineRows.push({...row, machine: currentMachine});
  }
}
return [{json: {type: 'machine', date: dateStr, rows: machineRows}}];
"""

# -------------------------------------------------------
# CODE: FORMAT HISTORY (from GSheets read)
# -------------------------------------------------------
FORMAT_HISTORY_CODE = r"""
const rows = $input.all().map(i => i.json);
return [{json: {type: 'history', rows}}];
"""

# -------------------------------------------------------
# CODE: MAIN PROCESS (canon + aggregate + predict)
# -------------------------------------------------------
PROCESS_CODE = CANON_JS + r"""

function canon(name) {
  if (!name) return null;
  const t = String(name).trim();
  if (CANON.hasOwnProperty(t)) return CANON[t];
  return t;
}

const allItems = $input.all();
const salesItem     = allItems.find(i => i.json.type === 'sales');
const refillingItem = allItems.find(i => i.json.type === 'refilling');
const machineItem   = allItems.find(i => i.json.type === 'machine');
const historyItem   = allItems.find(i => i.json.type === 'history');

const dateStr      = salesItem.json.date;
const historyRows  = historyItem ? historyItem.json.rows : [];

// ── DAILY SALES ──────────────────────────────────────────
const dailySales = salesItem.json.rows
  .map(r => ({
    date:           dateStr,
    product_id:     String(r['Product ID'] || ''),
    canonical_name: canon(r['Product Name']),
    raw_name:       String(r['Product Name'] || '').trim(),
    brand:          String(r['Brand Name'] || '').trim(),
    category:       String(r['Category'] || '').trim(),
    price:          Number(r['Price']) || 0,
    cashless_qty:   Number(r['Cashless Quantity']) || 0,
    total_qty:      Number(r['Total Quantity']) || 0,
    cashless_sales: Number(r['Cashless Sales']) || 0,
    total_sales:    Number(r['Total Sales']) || 0,
  }))
  .filter(r => r.canonical_name !== null);

// ── MACHINE SALES ─────────────────────────────────────────
const machineSales = machineItem.json.rows
  .map(r => ({
    date:           dateStr,
    machine:        String(r.machine || ''),
    product_id:     String(r['Product ID'] || ''),
    canonical_name: canon(r['Product Name']),
    brand:          String(r['Brand Name'] || '').trim(),
    category:       String(r['Category'] || '').trim(),
    price:          Number(r['Price']) || 0,
    cash_qty:       Number(r['Cash Quantity']) || 0,
    cashless_qty:   Number(r['Cashless Quantity']) || 0,
    total_qty:      Number(r['Total Quantity']) || 0,
    cash_sales:     Number(r['Cash Sales']) || 0,
    cashless_sales: Number(r['Cashless Sales']) || 0,
    total_sales:    Number(r['Total Sales']) || 0,
  }))
  .filter(r => r.canonical_name !== null);

// ── REFILLING EVENTS (only rows where something was added) ──
const refillingEvents = refillingItem.json.rows
  .map(r => ({
    date:           dateStr,
    product_id:     String(r['Product ID'] || ''),
    canonical_name: canon(r['Product Name']),
    raw_name:       String(r['Product Name'] || '').trim(),
    asset_code:     String(r['Asset Code'] || '').trim(),
    refiller:       String(r['Refiller Name'] || '').trim(),
    prev_qty:       Number(r['Previous Quantity']) || 0,
    qty_added:      Number(r['Quantity']) || 0,
    qty_after:      Number(r['Quantity After Refill']) || 0,
    price:          Number(r['Price']) || 0,
    amount:         Number(r['Amount']) || 0,
  }))
  .filter(r => r.canonical_name !== null && r.qty_added > 0);

// ── CURRENT STOCK (latest qty_after per product+machine slot) ──
const latestSlot = {};
refillingItem.json.rows.forEach(r => {
  const name = canon(r['Product Name']);
  if (!name) return;
  const key = `${r['Product ID']}_${r['Asset Code']}`;
  latestSlot[key] = { name, qty: Number(r['Quantity After Refill']) || 0 };
});
const currentStock = {};
Object.values(latestSlot).forEach(({name, qty}) => {
  currentStock[name] = (currentStock[name] || 0) + qty;
});

// ── PREDICTIONS ───────────────────────────────────────────
const predictions = dailySales.map(row => {
  const name = row.canonical_name;
  const hist = historyRows
    .filter(h => h.canonical_name === name)
    .sort((a, b) => a.date > b.date ? 1 : -1);

  const last7  = hist.slice(-7).map(h => Number(h.total_qty) || 0);
  const last30 = hist.slice(-30).map(h => Number(h.total_qty) || 0);

  const avg = arr => arr.length > 0 ? arr.reduce((s, v) => s + v, 0) / arr.length : null;
  const avg7  = avg(last7)  ?? row.total_qty;
  const avg30 = avg(last30) ?? row.total_qty;

  // Linear trend (slope) over last 7 days
  let slope = 0;
  if (last7.length >= 3) {
    const n = last7.length;
    const xm = (n - 1) / 2;
    const ym = avg7;
    let num = 0, den = 0;
    last7.forEach((y, x) => { num += (x - xm) * (y - ym); den += (x - xm) ** 2; });
    slope = den > 0 ? num / den : 0;
  }

  const predicted_qty = Math.max(0, Math.round(avg7 + slope));
  const stock = currentStock[name] || 0;
  const dts = avg7 > 0 ? Math.floor(stock / avg7) : null;

  return {
    date_run:                   dateStr,
    canonical_name:             name,
    brand:                      row.brand,
    category:                   row.category,
    price:                      row.price,
    today_qty:                  row.total_qty,
    today_sales:                row.total_sales,
    avg_qty_7d:                 Math.round(avg7 * 10) / 10,
    avg_qty_30d:                Math.round(avg30 * 10) / 10,
    trend_slope_7d:             Math.round(slope * 10) / 10,
    predicted_tomorrow_qty:     predicted_qty,
    predicted_tomorrow_revenue: predicted_qty * row.price,
    current_stock:              stock,
    days_to_stockout:           dts !== null ? dts : 'N/A',
    reorder_alert:              (dts !== null && dts <= 2) ? 'YES' : 'No',
    history_days_available:     hist.length,
  };
}).sort((a, b) => b.today_sales - a.today_sales);

return [{json: {dailySales, machineSales, refillingEvents, predictions}}];
"""

def expand_code(field):
    return f"const data = $input.first().json;\nreturn data.{field}.map(row => ({{json: row}}));"

# -------------------------------------------------------
# Build daily workflow
# -------------------------------------------------------
def gsheets_node(node_id, name, op, sheet_name, pos, is_append=True):
    params = {
        "operation": op,
        "documentId": {"__rl": True, "value": SPREADSHEET_ID, "mode": "id"},
        "sheetName": {"__rl": True, "value": sheet_name, "mode": "name"},
    }
    if is_append:
        params["columns"] = {"mappingMode": "autoMapInputData", "value": {}, "matchingColumns": []}
        params["options"] = {"cellFormat": "RAW"}
    else:
        params["options"] = {}
    return {
        "id": node_id,
        "name": name,
        "type": "n8n-nodes-base.googleSheets",
        "typeVersion": 4.4,
        "position": pos,
        "parameters": params,
        "credentials": {GSHEETS_CRED: {"id": "1", "name": "Google Sheets account"}},
    }

def gdrive_search_node(node_id, name, search_expr, pos):
    return {
        "id": node_id,
        "name": name,
        "type": "n8n-nodes-base.googleDrive",
        "typeVersion": 3,
        "position": pos,
        "parameters": {
            "operation": "search",
            "queryString": search_expr,
            "limit": 1,
            "options": {"fields": "id,name"},
        },
        "credentials": {GDRIVE_CRED: {"id": "2", "name": "Google Drive account"}},
    }

def gdrive_download_node(node_id, name, pos):
    return {
        "id": node_id,
        "name": name,
        "type": "n8n-nodes-base.googleDrive",
        "typeVersion": 3,
        "position": pos,
        "parameters": {
            "operation": "download",
            "fileId": {"__rl": True, "value": "={{ $json.id }}", "mode": "id"},
            "options": {"fileName": "={{ $json.name }}"},
        },
        "credentials": {GDRIVE_CRED: {"id": "2", "name": "Google Drive account"}},
    }

def xlsx_parse_node(node_id, name, pos, header_row=True):
    return {
        "id": node_id,
        "name": name,
        "type": "n8n-nodes-base.spreadsheetFile",
        "typeVersion": 2,
        "position": pos,
        "parameters": {
            "operation": "fromFile",
            "binaryPropertyName": "data",
            "options": {"headerRow": header_row, "includeEmptyCells": False},
        },
    }

def code_node(node_id, name, code, pos):
    return {
        "id": node_id,
        "name": name,
        "type": "n8n-nodes-base.code",
        "typeVersion": 2,
        "position": pos,
        "parameters": {"jsCode": code, "mode": "runOnceForAllItems"},
    }

nodes = [
    # 1. Schedule trigger (9 AM IST = 3:30 AM UTC)
    {
        "id": "sched-001",
        "name": "Schedule Trigger",
        "type": "n8n-nodes-base.scheduleTrigger",
        "typeVersion": 1.2,
        "position": [0, 300],
        "parameters": {
            "rule": {"interval": [{"field": "cronExpression", "expression": "30 3 * * *"}]}
        },
    },
    # 2. Set Date
    code_node("code-date", "Set Date", SET_DATE_CODE, [220, 300]),

    # ── SALES BRANCH ──
    gdrive_search_node("gds-sales", "Search Sales File",
        "={{ 'name = \\'' + $json.salesFile + '\\'' }}", [440, 100]),
    gdrive_download_node("gdd-sales", "Download Sales File", [660, 100]),
    xlsx_parse_node("xls-sales", "Parse Sales XLSX", [880, 100], True),
    code_node("agg-sales", "Agg Sales", AGG_SALES_CODE, [1100, 100]),

    # ── REFILLING BRANCH ──
    gdrive_search_node("gds-ref", "Search Refilling File",
        "={{ 'name = \\'' + $json.refillingFile + '\\'' }}", [440, 300]),
    gdrive_download_node("gdd-ref", "Download Refilling File", [660, 300]),
    xlsx_parse_node("xls-ref", "Parse Refilling XLSX", [880, 300], True),
    code_node("agg-ref", "Agg Refilling", AGG_REFILLING_CODE, [1100, 300]),

    # ── MACHINE BRANCH ──
    gdrive_search_node("gds-mach", "Search Machine File",
        "={{ 'name = \\'' + $json.machineFile + '\\'' }}", [440, 500]),
    gdrive_download_node("gdd-mach", "Download Machine File", [660, 500]),
    xlsx_parse_node("xls-mach", "Parse Machine XLSX (No Header)", [880, 500], False),
    code_node("agg-mach", "Agg Machine", AGG_MACHINE_CODE, [1100, 500]),

    # ── HISTORY BRANCH ──
    {
        "id": "gs-history",
        "name": "Read History",
        "type": "n8n-nodes-base.googleSheets",
        "typeVersion": 4.4,
        "position": [440, 700],
        "parameters": {
            "operation": "read",
            "documentId": {"__rl": True, "value": SPREADSHEET_ID, "mode": "id"},
            "sheetName": {"__rl": True, "value": "Daily Sales", "mode": "name"},
            "options": {},
        },
        "credentials": {GSHEETS_CRED: {"id": "1", "name": "Google Sheets account"}},
        "continueOnFail": True,
    },
    code_node("fmt-hist", "Format History", FORMAT_HISTORY_CODE, [660, 700]),

    # ── MERGE ──
    {
        "id": "merge-all",
        "name": "Merge All",
        "type": "n8n-nodes-base.merge",
        "typeVersion": 3,
        "position": [1320, 300],
        "parameters": {"mode": "combineAll", "options": {}},
    },

    # ── MAIN PROCESS ──
    code_node("proc-main", "Process & Predict", PROCESS_CODE, [1540, 300]),

    # ── DAILY SALES OUTPUT ──
    code_node("exp-sales", "Expand Daily Sales", expand_code("dailySales"), [1760, 100]),
    gsheets_node("gs-ws-sales", "Write Daily Sales", "appendOrUpdate", "Daily Sales", [1980, 100]),

    # ── MACHINE SALES OUTPUT ──
    code_node("exp-mach", "Expand Machine Sales", expand_code("machineSales"), [1760, 300]),
    gsheets_node("gs-ws-mach", "Write Machine Sales", "appendOrUpdate", "Machine Sales", [1980, 300]),

    # ── REFILLING OUTPUT ──
    code_node("exp-ref", "Expand Refilling Events", expand_code("refillingEvents"), [1760, 500]),
    gsheets_node("gs-ws-ref", "Write Refilling Events", "appendOrUpdate", "Refilling Events", [1980, 500]),

    # ── PREDICTIONS OUTPUT ──
    code_node("exp-pred", "Expand Predictions", expand_code("predictions"), [1760, 700]),
    gsheets_node("gs-ws-pred", "Write Predictions", "appendOrUpdate", "Predictions", [1980, 700]),
]

connections = {
    "Schedule Trigger": {"main": [[{"node": "Set Date", "type": "main", "index": 0}]]},
    "Set Date": {"main": [[
        {"node": "Search Sales File", "type": "main", "index": 0},
        {"node": "Search Refilling File", "type": "main", "index": 0},
        {"node": "Search Machine File", "type": "main", "index": 0},
        {"node": "Read History", "type": "main", "index": 0},
    ]]},
    "Search Sales File":     {"main": [[{"node": "Download Sales File", "type": "main", "index": 0}]]},
    "Download Sales File":   {"main": [[{"node": "Parse Sales XLSX", "type": "main", "index": 0}]]},
    "Parse Sales XLSX":      {"main": [[{"node": "Agg Sales", "type": "main", "index": 0}]]},
    "Agg Sales":             {"main": [[{"node": "Merge All", "type": "main", "index": 0}]]},
    "Search Refilling File": {"main": [[{"node": "Download Refilling File", "type": "main", "index": 0}]]},
    "Download Refilling File":{"main":[[{"node": "Parse Refilling XLSX", "type": "main", "index": 0}]]},
    "Parse Refilling XLSX":  {"main": [[{"node": "Agg Refilling", "type": "main", "index": 0}]]},
    "Agg Refilling":         {"main": [[{"node": "Merge All", "type": "main", "index": 1}]]},
    "Search Machine File":   {"main": [[{"node": "Download Machine File", "type": "main", "index": 0}]]},
    "Download Machine File": {"main": [[{"node": "Parse Machine XLSX (No Header)", "type": "main", "index": 0}]]},
    "Parse Machine XLSX (No Header)": {"main": [[{"node": "Agg Machine", "type": "main", "index": 0}]]},
    "Agg Machine":           {"main": [[{"node": "Merge All", "type": "main", "index": 2}]]},
    "Read History":          {"main": [[{"node": "Format History", "type": "main", "index": 0}]]},
    "Format History":        {"main": [[{"node": "Merge All", "type": "main", "index": 3}]]},
    "Merge All":             {"main": [[{"node": "Process & Predict", "type": "main", "index": 0}]]},
    "Process & Predict": {"main": [[
        {"node": "Expand Daily Sales", "type": "main", "index": 0},
        {"node": "Expand Machine Sales", "type": "main", "index": 0},
        {"node": "Expand Refilling Events", "type": "main", "index": 0},
        {"node": "Expand Predictions", "type": "main", "index": 0},
    ]]},
    "Expand Daily Sales":     {"main": [[{"node": "Write Daily Sales", "type": "main", "index": 0}]]},
    "Expand Machine Sales":   {"main": [[{"node": "Write Machine Sales", "type": "main", "index": 0}]]},
    "Expand Refilling Events":{"main": [[{"node": "Write Refilling Events", "type": "main", "index": 0}]]},
    "Expand Predictions":     {"main": [[{"node": "Write Predictions", "type": "main", "index": 0}]]},
}

daily_wf = {
    "name": "Vendoge vNetra Daily Dashboard",
    "nodes": nodes,
    "connections": connections,
    "active": False,
    "settings": {"executionOrder": "v1"},
    "tags": [{"name": "vendoge"}],
}

# -------------------------------------------------------
# Build SETUP workflow
# -------------------------------------------------------
DAILY_SALES_HEADERS    = ["date","product_id","canonical_name","raw_name","brand","category","price","cashless_qty","total_qty","cashless_sales","total_sales"]
MACHINE_SALES_HEADERS  = ["date","machine","product_id","canonical_name","brand","category","price","cash_qty","cashless_qty","total_qty","cash_sales","cashless_sales","total_sales"]
REFILLING_HEADERS      = ["date","product_id","canonical_name","raw_name","asset_code","refiller","prev_qty","qty_added","qty_after","price","amount"]
PREDICTIONS_HEADERS    = ["date_run","canonical_name","brand","category","price","today_qty","today_sales","avg_qty_7d","avg_qty_30d","trend_slope_7d","predicted_tomorrow_qty","predicted_tomorrow_revenue","current_stock","days_to_stockout","reorder_alert","history_days_available"]

def gs_write_headers(node_id, name, sheet_name, headers, pos):
    row_values = [{"fieldId": h, "fieldValue": h} for h in headers]
    return {
        "id": node_id,
        "name": name,
        "type": "n8n-nodes-base.googleSheets",
        "typeVersion": 4.4,
        "position": pos,
        "parameters": {
            "operation": "appendOrUpdate",
            "documentId": {"__rl": True, "value": "={{ $('Create Dashboard Sheet').first().json.spreadsheetId }}", "mode": "id"},
            "sheetName": {"__rl": True, "value": sheet_name, "mode": "name"},
            "columns": {
                "mappingMode": "defineBelow",
                "value": {h: h for h in headers},
                "matchingColumns": [],
            },
            "options": {},
        },
        "credentials": {GSHEETS_CRED: {"id": "1", "name": "Google Sheets account"}},
    }

SETUP_INIT_CODE = """
// Output one item per sheet so we can create them
return [
  {json: {sheetTitle: 'Daily Sales'}},
  {json: {sheetTitle: 'Machine Sales'}},
  {json: {sheetTitle: 'Refilling Events'}},
  {json: {sheetTitle: 'Predictions'}},
];
"""

SETUP_CREATE_SHEETS_CODE = """
// After spreadsheet creation, create extra sheets via Sheets API
// The spreadsheet is created with one default sheet; rename it to 'Daily Sales'
// Additional sheets are created by the Google Sheets node below
const ssId = $input.first().json.spreadsheetId;
return [{json: {spreadsheetId: ssId, message: 'Spreadsheet created: ' + ssId}}];
"""

SETUP_DONE_CODE = """
const ssId = $('Create Dashboard Sheet').first().json.spreadsheetId;
return [{json: {
  message: 'Setup complete!',
  spreadsheetId: ssId,
  nextStep: 'Copy the spreadsheetId above and paste it into the SPREADSHEET_ID_HERE placeholder in the Daily workflow nodes.',
}}];
"""

setup_nodes = [
    {
        "id": "setup-trig",
        "name": "Run Setup Once",
        "type": "n8n-nodes-base.manualTrigger",
        "typeVersion": 1,
        "position": [0, 300],
        "parameters": {},
    },
    {
        "id": "setup-create",
        "name": "Create Dashboard Sheet",
        "type": "n8n-nodes-base.googleSheets",
        "typeVersion": 4.4,
        "position": [220, 300],
        "parameters": {
            "operation": "create",
            "title": "Vendoge vNetra Dashboard",
            "sheetsUi": {
                "sheetValues": [
                    {"title": "Daily Sales"},
                    {"title": "Machine Sales"},
                    {"title": "Refilling Events"},
                    {"title": "Predictions"},
                ]
            },
        },
        "credentials": {GSHEETS_CRED: {"id": "1", "name": "Google Sheets account"}},
    },
    # Write headers to each sheet
    gs_write_headers("hdr-sales", "Headers: Daily Sales",    "Daily Sales",     DAILY_SALES_HEADERS,   [440, 100]),
    gs_write_headers("hdr-mach",  "Headers: Machine Sales",  "Machine Sales",   MACHINE_SALES_HEADERS, [440, 260]),
    gs_write_headers("hdr-ref",   "Headers: Refilling",      "Refilling Events",REFILLING_HEADERS,     [440, 420]),
    gs_write_headers("hdr-pred",  "Headers: Predictions",    "Predictions",     PREDICTIONS_HEADERS,   [440, 580]),
    code_node("setup-done", "Setup Done – Copy Spreadsheet ID", SETUP_DONE_CODE, [660, 300]),
]

setup_connections = {
    "Run Setup Once": {"main": [[{"node": "Create Dashboard Sheet", "type": "main", "index": 0}]]},
    "Create Dashboard Sheet": {"main": [[
        {"node": "Headers: Daily Sales", "type": "main", "index": 0},
        {"node": "Headers: Machine Sales", "type": "main", "index": 0},
        {"node": "Headers: Refilling", "type": "main", "index": 0},
        {"node": "Headers: Predictions", "type": "main", "index": 0},
    ]]},
    "Headers: Daily Sales":  {"main": [[{"node": "Setup Done – Copy Spreadsheet ID", "type": "main", "index": 0}]]},
}

setup_wf = {
    "name": "Vendoge vNetra – Setup (Run Once)",
    "nodes": setup_nodes,
    "connections": setup_connections,
    "active": False,
    "settings": {"executionOrder": "v1"},
    "tags": [{"name": "vendoge"}],
}

with open("/home/user/cloned_n8n_skills/vendoge_daily_workflow.json", "w") as f:
    json.dump(daily_wf, f, indent=2, ensure_ascii=False)

with open("/home/user/cloned_n8n_skills/vendoge_setup_workflow.json", "w") as f:
    json.dump(setup_wf, f, indent=2, ensure_ascii=False)

print("Done. Files written.")
print("Daily workflow nodes:", len(nodes))
print("Setup workflow nodes:", len(setup_nodes))
