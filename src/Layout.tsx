import { Outlet } from "react-router-dom";
import { Header } from "@/components/site/Header";
import { Footer } from "@/components/site/Footer";
import { AuthProvider } from "@/hooks/use-auth";

export function Layout() {
  return (
    <AuthProvider>
      <div className="flex min-h-screen flex-col font-sans">
        <Header />
        <main className="flex-1"><Outlet /></main>
        <Footer />
      </div>
    </AuthProvider>
  );
}
