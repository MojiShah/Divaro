import { Layers } from "lucide-react";
import { Card, CardContent } from "../ui/card";

interface IAdsSummaryProps {
    total:number;
}

export function AdsSummary({total}:IAdsSummaryProps){
    return(
        <Card className="max-w-sm gap-0 border-border py-0 shadow-sm">
            <CardContent className="p-5">
                <div className=" flex items-center justify-between gap-4">

                    <div className="space-y-3">
                        <p className=" text-sm font-medium text-muted-foreground ">تعداد کل آگهی‌ها</p>
                        <p className=" text-3xl font-extrabold tabular-nums ">{total.toLocaleString("fa-IR")}</p>
                        <p className="text-xs text-muted-foreground"> آگهی‌های موجود در سامانه</p>
                    </div>

                    <div className="flex size-14 items-center justify-center rounded-2xl bg-primary/10 text-primary">
                        <Layers className="size-7" />
                    </div>
                    
                </div>
            </CardContent>
        </Card>
    )
}