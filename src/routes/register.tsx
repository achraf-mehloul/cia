import { Link, useNavigate } from "react-router-dom";
import { useState } from "react";
import { toast } from "sonner";
import { Input } from "@/components/ui/input";
import { Textarea } from "@/components/ui/textarea";
import { Label } from "@/components/ui/label";
import { Button } from "@/components/ui/button";
import { useAuth } from "@/hooks/use-auth";
import { YEARS } from "@/lib/registration";
export default function Register() {
  const navigate = useNavigate();
  const { register } = useAuth();
  const [f, setF] = useState({ first_name: "", last_name: "", date_of_birth: "", major: "", academic_year: "", interests: "", bio: "", email: "", password: "" });
  const [busy, setBusy] = useState(false);
  const set = (k: keyof typeof f) => (e: React.ChangeEvent<HTMLInputElement | HTMLTextAreaElement | HTMLSelectElement>) => setF({ ...f, [k]: e.target.value });
  const submit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (f.password.length < 8) { toast.error("كلمة المرور يجب أن تكون 8 أحرف على الأقل"); return; }
    setBusy(true);
    try {
      const user = await register(f);
      if (user.is_admin) { toast.success("تم إنشاء حساب الأدمن"); navigate("/admin", { replace: true }); }
      else { toast.success("تم إنشاء الحساب"); navigate("/dashboard", { replace: true }); }
    } catch (err) { toast.error(err instanceof Error ? err.message : "فشل التسجيل"); }
    finally { setBusy(false); }
  };
  return (
    <div className="mx-auto max-w-3xl px-4 py-10">
      <h1 className="font-display text-3xl font-bold">إنشاء حساب</h1>
      <p className="mt-2 text-muted-foreground">لديك حساب؟ <Link to="/auth" className="font-medium text-primary">تسجيل الدخول</Link></p>
      <form onSubmit={submit} className="glass-panel mt-6 space-y-4 rounded-lg p-4 sm:p-8">
        <div className="grid gap-4 sm:grid-cols-2">
          <div className="space-y-2"><Label htmlFor="fn">الاسم</Label><Input id="fn" value={f.first_name} onChange={set("first_name")} /></div>
          <div className="space-y-2"><Label htmlFor="ln">اللقب</Label><Input id="ln" value={f.last_name} onChange={set("last_name")} /></div>
          <div className="space-y-2"><Label htmlFor="dob">تاريخ الميلاد</Label><Input id="dob" type="date" value={f.date_of_birth} onChange={set("date_of_birth")} /></div>
          <div className="space-y-2"><Label htmlFor="major">التخصص</Label><Input id="major" value={f.major} onChange={set("major")} /></div>
          <div className="space-y-2">
            <Label htmlFor="year">السنة الدراسية</Label>
            <select id="year" value={f.academic_year} onChange={set("academic_year")} className="h-10 w-full rounded-md border border-input bg-background px-3">
              <option value="">اختر</option>
              {YEARS.map((y) => <option key={y}>{y}</option>)}
            </select>
          </div>
          <div className="space-y-2"><Label htmlFor="interests">الاهتمامات</Label><Input id="interests" value={f.interests} onChange={set("interests")} /></div>
        </div>
        <div className="space-y-2"><Label htmlFor="bio">نبذة</Label><Textarea id="bio" value={f.bio} onChange={set("bio")} /></div>
        <div className="space-y-2"><Label htmlFor="email">البريد الإلكتروني</Label><Input id="email" type="email" required value={f.email} onChange={set("email")} /></div>
        <div className="space-y-2"><Label htmlFor="password">كلمة المرور (8+)</Label><Input id="password" type="password" required value={f.password} onChange={set("password")} /></div>
        <Button type="submit" disabled={busy} className="w-full">{busy ? "جاري..." : "إنشاء الحساب"}</Button>
      </form>
    </div>
  );
}
