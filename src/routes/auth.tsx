import { Link, useNavigate } from "react-router-dom";
import { useState } from "react";
import { toast } from "sonner";
import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";
import { Button } from "@/components/ui/button";
import { Logo } from "@/components/site/Logo";
import { useAuth } from "@/hooks/use-auth";
export default function AuthPage() {
  const navigate = useNavigate();
  const { login } = useAuth();
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [busy, setBusy] = useState(false);
  const submit = async (e: React.FormEvent) => {
    e.preventDefault();
    setBusy(true);
    try {
      const u = await login(email.trim(), password);
      if (u.is_admin) { toast.success("مرحباً أيها الأدمن"); navigate("/admin", { replace: true }); }
      else { toast.success("تم تسجيل الدخول"); navigate("/dashboard", { replace: true }); }
    } catch (err) { toast.error(err instanceof Error ? err.message : "فشل تسجيل الدخول"); }
    finally { setBusy(false); }
  };
  return (
    <div className="flex min-h-[70vh] items-center justify-center bg-muted/40 px-4 py-16">
      <form onSubmit={submit} className="w-full max-w-md space-y-5 rounded-3xl border border-border glass-panel p-5 sm:p-8">
        <Logo className="mx-auto h-14" />
        <h1 className="text-center font-display text-2xl font-bold">تسجيل الدخول</h1>
        <div className="space-y-2"><Label htmlFor="email">البريد الإلكتروني</Label><Input id="email" type="email" required value={email} onChange={(e) => setEmail(e.target.value)} /></div>
        <div className="space-y-2"><Label htmlFor="password">كلمة المرور</Label><Input id="password" type="password" required value={password} onChange={(e) => setPassword(e.target.value)} /></div>
        <Button type="submit" disabled={busy} className="w-full rounded-full">{busy ? "جاري..." : "دخول"}</Button>
        <div className="text-center text-sm"><Link to="/register" className="font-medium text-primary">إنشاء حساب جديد</Link></div>
      </form>
    </div>
  );
}
