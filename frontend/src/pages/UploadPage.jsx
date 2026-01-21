// import { useState } from "react";

// export default function UploadPage({ onUploaded }) {
//   const [file, setFile] = useState(null);
//   const [loading, setLoading] = useState(false);

//   const uploadFile = async () => {
//     if (!file) return;

//     setLoading(true);

//     const formData = new FormData();
//     formData.append("file", file);

//     const res = await fetch("http://localhost:8000/upload", {
//       method: "POST",
//       body: formData
//     });

//     const data = await res.json();
//     setLoading(false);

//     onUploaded(data.document_id);
//   };

//   return (
//     <div>
//       <h2>Upload Document</h2>

//       <input
//         type="file"
//         accept=".pdf,.txt,.md"
//         onChange={(e) => setFile(e.target.files[0])}
//       />

//       <button onClick={uploadFile} disabled={loading}>
//         {loading ? "Uploading..." : "Upload"}
//       </button>
//     </div>
//   );
// }



import { useState } from "react";

export default function UploadPage({ onUploaded }) {
  const [file, setFile] = useState(null);
  const [loading, setLoading] = useState(false);

  const uploadFile = async () => {
    if (!file) return;

    setLoading(true);

    const formData = new FormData();
    formData.append("file", file);

    const res = await fetch("http://localhost:8000/upload", {
      method: "POST",
      body: formData,
    });

    const data = await res.json();
    setLoading(false);

    onUploaded(data.document_id);
  };

  return (
    <div className="space-y-6">
      <h2 className="text-2xl font-semibold text-gray-800">
        Upload Document
      </h2>

      <input
        type="file"
        accept=".pdf,.txt,.md"
        onChange={(e) => setFile(e.target.files[0])}
        className="block w-full text-sm text-gray-600
                   file:mr-4 file:py-2 file:px-4
                   file:rounded file:border-0
                   file:bg-blue-600 file:text-white
                   hover:file:bg-blue-700"
      />

      <button
        onClick={uploadFile}
        disabled={loading}
        className="w-full bg-blue-600 text-white py-2 rounded
                   hover:bg-blue-700 transition disabled:opacity-50"
      >
        {loading ? "Uploading..." : "Upload"}
      </button>
    </div>
  );
}
