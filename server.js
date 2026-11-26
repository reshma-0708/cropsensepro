require('dotenv').config();

const express = require('express');
const path = require('path');
const cors = require('cors');
const bcrypt = require('bcrypt');
const { createClient } = require('@supabase/supabase-js');

const app = express();

// ✅ Middleware
app.use(cors());
app.use(express.json());

// ✅ Supabase Initialization
const supabaseUrl = process.env.SUPABASE_URL;
const supabaseKey = process.env.SUPABASE_KEY;
const supabase = createClient(supabaseUrl, supabaseKey);

// ✅ Public Folder Setup
const publicDirectory = path.join(__dirname, 'public');
app.use(express.static(publicDirectory));

app.get('/', (req, res) => {
  res.sendFile(path.join(publicDirectory, 'index.html'));
});

// ✅ Test Supabase Connection
async function testConnection() {
  const { error } = await supabase
    .from('users')
    .select('*')
    .limit(1);

  if (error) {
    console.error('❌ Supabase Error:', error.message);
  } else {
    console.log('⚡ Connected to Supabase successfully!');
  }
}

testConnection();

// ✅ Register Route (ONLY ONE VERSION — HASHED)
app.post('/api/register', async (req, res) => {
  try {
    const { name, email, phone, password } = req.body;

    if (!name || !email || !phone || !password) {
      return res.status(400).json({ message: "All fields are required" });
    }

    // 🔐 Hash password
    const hashedPassword = await bcrypt.hash(password, 10);

    const { error } = await supabase
      .from('users')
      .insert([{
        name,
        email,
        phone,
        password: hashedPassword
      }]);

    if (error) {
      return res.status(400).json({ error: error.message });
    }

    res.status(200).json({ message: "User registered securely!" });

  } catch (err) {
    console.error(err);
    res.status(500).json({ message: "Server error" });
  }
});

// ✅ Start Server
const PORT = process.env.PORT || 5001;

app.listen(PORT, () => {
  console.log(`✅ SUCCESS! Server running on http://localhost:${PORT}`);
});