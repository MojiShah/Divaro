export function formatPrice(price:number): string{
    return Intl.NumberFormat("fa-IR").format(price) + " تومان"
}

export function formatDate(date:string):string{
    return new Intl.DateTimeFormat("fa-IR",{
        calendar : "persian",
        year: "numeric",
        month: "long",
        day: "numeric",
        timeZone: "Asia/Tehran",
    }).format(new Date(date))
}

export function getMediaUrl(path:string):string{

    const apiUrl = new URL (
        import.meta.env.VITE_API_URL || "/api",
        window.location.origin
    );
    const mediaBase = import.meta.env.VITE_MEDIA_URL ||  apiUrl.origin;
    const baseUrl = new URL(mediaBase,window.location.origin);
    return new URL(path,baseUrl).href
}