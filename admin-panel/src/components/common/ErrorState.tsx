import { AlertCircle, RefreshCw } from "lucide-react";
import { Button } from "../ui/button";

interface IErrorStateProps {
    message: string;
    onRetry: () => void;
}


export default function ErrorState({message,onRetry}:IErrorStateProps) {
  return (
    <div className=" flex flex-col items-center gap-4 px-6 py-14 text-center" role="alert">
        <div className="flex size-16 items-center justify-center rounded-2xl bg-destructive/10 text-destructive">
            <AlertCircle className="size-8" />
        </div>

        <h2 className="text-lg font-bold">خطا در دریافت اطلاعات</h2>
        <p className="text-sm text-muted-foreground">{message}</p>
        <Button variant="outline" onClick={onRetry}>
            <RefreshCw className="size-4" />تلاش مجدد
        </Button>
    </div>
  )
}
