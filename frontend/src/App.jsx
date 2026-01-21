// import { useState } from "react";
// import UploadPage from "./pages/UploadPage";
// import ChatPage from "./pages/ChatPage";

// export default function App() {
//   const [documentId, setDocumentId] = useState(null);

//   return (
//     <div style={{ padding: "20px" }}>
//       {!documentId ? (
//         <UploadPage onUploaded={setDocumentId} />
//       ) : (
//         <ChatPage documentId={documentId} />
//       )}
//     </div>
//   );
// }


import { useState } from "react";
import UploadPage from "./pages/UploadPage";
import ChatPage from "./pages/ChatPage";

export default function App() {
  const [documentId, setDocumentId] = useState(null);

  return (
    <div className="min-h-screen bg-gray-100 flex justify-center items-center">
      <div className="w-full max-w-3xl bg-white shadow-lg rounded-lg p-6">
        {!documentId ? (
          <UploadPage onUploaded={setDocumentId} />
        ) : (
          <ChatPage documentId={documentId} />
        )}
      </div>
    </div>
  );
}
