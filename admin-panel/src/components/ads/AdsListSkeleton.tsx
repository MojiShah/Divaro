import { Skeleton } from "../ui/skeleton";

export default function AdsListSkeleton() {
  return (
    <div role="status" aria-label="در حال دریافت آگهی‌ها" className="space-y-3">
        {Array.from({ length:4}).map((_,index)=>(
            <div key={index} className="flex items-center gap-4 rounded-xl border p-4">
                <Skeleton className="size-16 shrink-0 rounded-lg motion-reduce:animate-none" />

                <div className="flex-1 space-y-3">
                    <Skeleton className="h-4 w-2/3 motion-reduce:animate-none"/>
                    <Skeleton className="h-3 w-1/3 motion-reduce:animate-none"/>
                </div>
                    
                <Skeleton className=" hidden h-4 w-24 md:block motion-reduce:animate-none " />
            </div>
        ))}
    </div>
  )
}
