
import { useEffect, useState } from 'react';
import {AlertCircle, CheckCircle2, LayoutDashboard, LoaderCircle } from "lucide-react"
import './App.css'

type ApiStatus = "loading" | "online" | "offline";

function App() {
  const [status,setStatus] = useState<ApiStatus>("loading");
  useEffect(()=>{
    const checkApi = async () =>{
      try {
        const url = `${import.meta.env.VITE_API_URL}/health/`;
        const response = await fetch(url);
        if (!response.ok) 
          throw new Error(`HTTP Error: ${response.status}`);

        const data = await response.json();
        setStatus(data.status === "ok" ? "online" : "offline")
      } catch (error) {
        console.error("API Connection Error:", error);
        setStatus("offline");
      }
    }
    
    checkApi();
  },[])

  return (
    <div className='min-h-screen bg-stone-100'>
      <header className="bg-white border-b border-stone-200 px-6 py-5 flex items-center justify-between">

        <h1 className="text-2xl font-bold text-red-700">پنل مدیریت دیوارو.</h1>
        <span className="text-sm text-stone-500">Version 0.1.0</span>
      </header>

       <main className="max-w-6xl mx-auto p-6">

        <div className="flex items-center gap-3 mb-8">
          <LayoutDashboard className="text-red-700" />
          <h2 className="text-2xl font-bold text-stone-900">داشبورد مدیریت</h2>
        </div>

        <section className="bg-white p-6 rounded-2xl border border-stone-200">
          <h3 className="font-bold text-stone-800 mb-5">وضعیت اتصال به API</h3>

          {status === "loading" && (
            <div className="flex gap-2 text-stone-500">
              <LoaderCircle className="animate-spin" />
              در حال بررسی اتصال...
            </div>
          )}

          {status === "online" && (
            <div className="flex gap-2 text-emerald-700 bg-emerald-50 rounded-xl p-4">
              <CheckCircle2 />
              اتصال به بک‌اند برقرار است
            </div>
          )}

          {status === "offline" && (
            <div className="flex gap-2 text-red-700 bg-red-50 rounded-xl p-4">
              <AlertCircle />
              اتصال به بک‌اند برقرار نیست
            </div>
          )}

        </section>

       </main>
    </div>
  )
}

export default App
