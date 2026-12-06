import { cn } from "@/lib/utils";
import { Layers, LayoutGrid } from "lucide-react"
import { NavLink } from "react-router-dom";


export default function AdminSidebar() {
    return (
        <aside className="flex flex-col gap-5 border-b bg-card p-4 
        lg:sticky lg:top-0 lg:h-svh lg:border-b-0 lg:border-e lg:p-5"
        >
            {/* Brand */}
            <div className="flex items-center gap-3">
                <div className="flex size-11 shrink-0 items-center justify-center rounded-xl bg-primary text-primary-foreground">
                    <Layers className="size-6" />
                </div>
                <div>
                    <p className="text-xl font-extrabold text-primary">دیوارو.</p>
                    <p className="text-xs text-muted-foreground">پنل مدیریت</p>
                </div>
            </div>

            {/* Navigation */}
            <nav aria-label="منوی مدیریت" className="space-y-2 lg:mt-6">

                <p className="hidden px-3 text-xs font-medium text-muted-foreground lg:block">فضای کاری</p>

                <NavLink 
                    to='/ads'
                    className={ ({isActive}) =>  
                        cn(
                            "flex items-center gap-3 rounded-xl px-4 py-3",
                            "text-sm font-medium transition-colors",
                            "focus-visible:outline-2 focus-visible:outline-ring",
                            isActive
                            ? "bg-accent text-accent-foreground"
                            : "text-muted-foreground hover:bg-muted"
                        )
                    }
                >
                    <LayoutGrid className="size-5" />مدیریت آگهی‌ها     
                </NavLink>

            </nav>

            {/* Footer */}
            <div className="mt-auto hidden border-t pt-4 text-xs text-muted-foreground lg:block">
                Divaro Admin · MVP
            </div>

        </aside>
    )
}
