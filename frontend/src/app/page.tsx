interface IHealthResponse {
  status:string;
  message:string;
}

async function getHealth(): Promise <IHealthResponse | null> {
  try {
    const response = await fetch(`${process.env.API_URL}/health/`,{cache:"no-store"})

    if (!response.ok)
      return null

    return response.json()
  } catch (error) {
    return null
  }
}

export default async function Home() {

  const health = await getHealth()
  return (
   <main className="min-h-screen bg-stone-100 flex items-center justify-center p-6">
      <section className="bg-white border border-stone-200 rounded-3xl p-10 max-w-lg w-full text-center shadow-sm">

        <span className="text-red-700 text-5xl font-bold">دیوارو</span>
        <h1 className="text-stone-900 text-2xl font-bold mt-6">سامانه آگهی آنلاین</h1>
        <p className="text-stone-500 mt-3">اولین نسخه پروژه فول‌استک دیوارو</p>

        <div className={`mt-8 rounded-xl p-4 ${
          health?.status === "ok" ? 
            "bg-emerald-50 text-emerald-700" :
            "bg-red-50 text-red-700"
          }`}
        >
            {health?.status === "ok"
            ? "اتصال به بک‌اند برقرار است"
            : "اتصال به بک‌اند برقرار نیست"}
        </div>

        <p className="text-stone-400 text-sm mt-6">
          Version 0.1.0
        </p>

      </section>
   </main>
  );
}
