import { ChevronLeft, Shield } from "lucide-react";
import { Badge } from "../ui/badge";


export default function AdminHeader() {
    return (
        <header className="flex min-h-16 items-center justify-between gap-3 border-b bg-card px-4 py-3 sm:px-6 lg:px-8">
            {/* Breadcrumb */}
            <div className="flex items-center gap-2 text-sm text-muted-foreground">
                <span className="hidden sm:inline"> مدیریت</span>
                <ChevronLeft className="hidden size-4 sm:block" />
                <span className="font-medium text-foreground">آگهی‌ها</span>
            </div>

            {/* Workspace */}
            <div className="flex items-center gap-3">
                {/* <Badge variant="secondary" className="hidden sm:inline-flex">MVP</Badge> */}
                <Badge
                    variant="secondary"
                    className="hidden sm:inline-flex"
                >
                    MVP
                </Badge>
                <div className="flex size-10 items-center justify-center rounded-full bg-muted text-muted-foreground">
                    <Shield className="size-5" />
                </div>
            </div>
        </header>
    )
}
