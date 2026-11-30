import { createBrowserRouter } from "react-router-dom";
import { Layout } from "./Layout";
import { ProtectedRoute } from "./components/site/ProtectedRoute";
import Index from "./routes/index";
import About from "./routes/about";
import Team from "./routes/team";
import Gallery from "./routes/gallery";
import Contact from "./routes/contact";
import Join from "./routes/join";
import AuthPage from "./routes/auth";
import Register from "./routes/register";
import Reset from "./routes/reset-password";
import Dashboard from "./routes/_authenticated/dashboard";
import Admin from "./routes/_authenticated/admin";

export const router = createBrowserRouter([
  {
    path: "/",
    element: <Layout />,
    children: [
      { index: true, element: <Index /> },
      { path: "about", element: <About /> },
      { path: "team", element: <Team /> },
      { path: "gallery", element: <Gallery /> },
      { path: "contact", element: <Contact /> },
      { path: "join", element: <Join /> },
      { path: "auth", element: <AuthPage /> },
      { path: "register", element: <Register /> },
      { path: "reset-password", element: <Reset /> },
      { path: "dashboard", element: <ProtectedRoute><Dashboard /></ProtectedRoute> },
      { path: "admin", element: <ProtectedRoute adminOnly><Admin /></ProtectedRoute> },
    ],
  },
]);
